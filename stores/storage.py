"""Where pictures uploaded in the admin live: an S3-style bucket (Neon Object Storage, RESEARCH.md §3.6).

Render's free disk is wiped on every restart, so a picture saved there would disappear. The bucket is public to
read, and visitors' browsers load pictures straight from it; only the server has the key to write.
Small on purpose (save, delete, address): names are random, so nothing is ever overwritten or searched for.
"""
import logging
from functools import lru_cache

from django.conf import settings
from django.core.files.base import ContentFile
from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible

log = logging.getLogger(__name__)
CACHE_CONTROL = "public, max-age=31536000, immutable"  # a new picture gets a new name, so browsers may keep it


class StorageUnavailable(Exception):
    """The bucket is not set up or did not answer. The admin shows a message instead of an error page."""


@lru_cache(maxsize=1)
def _client():
    import boto3  # here, not at the top: it takes memory, and only an upload needs it
    from botocore.config import Config

    return boto3.client(
        "s3", endpoint_url=settings.MEDIA_ENDPOINT, region_name=settings.MEDIA_REGION,
        aws_access_key_id=settings.MEDIA_KEY_ID, aws_secret_access_key=settings.MEDIA_SECRET,
        # two tries of at most 13 s: less than gunicorn's 30 s limit for a request
        config=Config(s3={"addressing_style": "path"}, connect_timeout=3, read_timeout=10,
                      retries={"total_max_attempts": 2}))


@deconstructible
class BucketStorage(Storage):
    def _call(self, method, **params):
        if not (settings.MEDIA_ENDPOINT and settings.MEDIA_BUCKET and settings.MEDIA_KEY_ID and settings.MEDIA_SECRET):
            raise StorageUnavailable("AWS_* / MEDIA_BUCKET are not set (see .env.example)")
        from botocore.exceptions import BotoCoreError, ClientError

        try:
            return getattr(_client(), method)(Bucket=settings.MEDIA_BUCKET, **params)
        except ValueError as exc:  # boto3 refuses a wrong endpoint address with a plain ValueError
            log.error("bucket: AWS_ENDPOINT_URL_S3 is not a valid https address")
            raise StorageUnavailable(f"{method}: wrong endpoint") from exc
        except (BotoCoreError, ClientError) as exc:
            log.exception("bucket: %s failed", method)
            raise StorageUnavailable(f"{method}: {type(exc).__name__}") from exc

    def _save(self, name, content):
        content.seek(0)
        self._call("put_object", Key=name, Body=content.read(), ContentType="image/webp", CacheControl=CACHE_CONTROL)
        return name

    def _open(self, name, mode="rb"):
        return ContentFile(self._call("get_object", Key=name)["Body"].read(), name=name)

    def delete(self, name):
        self._call("delete_object", Key=name)

    def exists(self, name):
        return False  # names are random (stores/pictures.py)

    def url(self, name):
        return f"{settings.MEDIA_ENDPOINT}/{settings.MEDIA_BUCKET}/{name}"
