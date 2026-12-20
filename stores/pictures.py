"""Pictures of stores and promotions.

1. Uploaded in the admin (PictureField, Stage 3-6): checked, made small, stored in a bucket (stores/storage.py).
2. Static files named by hand (Store.photo, Promotion.image): the demo pictures. In production {% static %} raises
   ValueError for a name that is not in the manifest, so one typing mistake turned the store page, /promos/ or the
   home page into an error 500 (independent review 2026-12-20). The admin form refuses such a name, and the pages
   fall back to the category photo or the icon.
"""
import io
import logging
import posixpath
import uuid
from functools import lru_cache
from pathlib import Path

from django import forms
from django.contrib import messages
from django.contrib.staticfiles import finders
from django.core.exceptions import SuspiciousFileOperation, ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile, UploadedFile
from django.db import models, transaction
from django.db.models.signals import post_delete
from django.dispatch import receiver
from django.http import HttpResponseRedirect
from PIL import Image, ImageChops, ImageFilter, ImageOps

from .storage import StorageUnavailable

log = logging.getLogger(__name__)

FORMATS = ("JPEG", "PNG", "WEBP")
MAX_BYTES = 10 * 1024 * 1024
MAX_SIDE = 1440  # twice the 720 px the pages show, sharp on phone screens
# Smaller pictures (thumbnails saved from a web page) are stretched on the page and look blurred
MIN_WIDTH, MIN_HEIGHT = 600, 400
# The frame of the pages. A higher picture is cropped to it at upload (developer, 2026-12-21)
FRAME = 16 / 10
# Pixels, not bytes, decide the memory a picture needs: a tiny file can unpack into gigabytes. A JPEG is read
# already reduced (draft), so it may be bigger; 50 million covers phone cameras.
MAX_PIXELS = {"JPEG": 50_000_000, "MPO": 50_000_000}  # MPO: a JPEG with extra pictures inside, some phones
MAX_PIXELS_OTHER = 25_000_000


@lru_cache(maxsize=512)  # the files only change with a deploy
def static_file_exists(path):
    """True for a path {% static %} can serve, e.g. "img/store/nova-shoes.webp"."""
    if "\\" in path or posixpath.normpath(path) != path:  # "img//a.webp" is found on disk but not in the manifest
        return False
    try:
        found = finders.find(path)
    except (SuspiciousFileOperation, ValueError):  # "../secret", "/etc/passwd", a NUL character
        return False
    return bool(found) and Path(found).is_file()


def missing_file_message(path):
    return f"Bunday fayl yo'q: static/{path}. Nomini tekshiring yoki bo'sh qoldiring."


def _crop_to_frame(picture):
    """Cut the top and bottom of a picture that is higher than the frame, keeping its sharpest part.

    A plain centre crop cut a shoe in half. The subject is usually in focus and the background is not, so the
    rows with the most fine detail are kept; a small bonus for the middle decides when the rows are alike.
    """
    height = round(picture.width / FRAME)
    if height >= picture.height:
        return picture
    small = picture.convert("L").resize((160, max(2, round(160 * picture.height / picture.width))))
    detail = ImageChops.difference(small, small.filter(ImageFilter.GaussianBlur(2)))
    rows = [sum(detail.crop((0, y, 160, y + 1)).tobytes()) for y in range(small.height)]
    window = min(round(160 / FRAME), small.height)
    last = small.height - window

    def score(top):
        off_centre = abs(top - last / 2) / (last / 2) if last else 0
        return sum(rows[top:top + window]) * (1 - 0.1 * off_centre), -off_centre

    top = max(range(last + 1), key=score)
    top = round((picture.height - height) * top / last) if last else 0
    return picture.crop((0, top, picture.width, top + height))


def to_webp(upload):
    """The uploaded picture as a new, small WebP file with a random name.

    Only the pixels are copied into a fresh image. That drops what a phone hides in a photo (the place it was
    taken, the camera), and a file that only pretends to be a picture never reaches the bucket.
    """
    if upload.size > MAX_BYTES:
        raise ValidationError(f"Rasm juda katta: eng ko'pi {MAX_BYTES // 1024 // 1024} MB.")
    try:
        upload.seek(0)
        with Image.open(upload, formats=FORMATS) as source:
            if source.width * source.height > MAX_PIXELS.get(source.format, MAX_PIXELS_OTHER):
                raise ValidationError("Rasm o'lchami juda katta. Kichikroq nusxasini yuklang.")
            source.draft("RGB", (MAX_SIDE, MAX_SIDE))
            picture = ImageOps.exif_transpose(source).convert("RGBA")  # phones store "turn me" as a note
    except ValidationError:
        raise
    except Exception:  # noqa: BLE001 - a broken file can fail inside Pillow in many ways
        raise ValidationError("Rasm o'qilmadi. JPG, PNG yoki WebP fayl yuklang.") from None
    if picture.width < MIN_WIDTH or picture.height < MIN_HEIGHT:
        raise ValidationError(f"Rasm juda kichik ({picture.width}×{picture.height}), saytda xira chiqadi. "
                              f"Kamida {MIN_WIDTH}×{MIN_HEIGHT} pikselli asl suratni yuklang.")
    picture = _crop_to_frame(picture)
    picture.thumbnail((MAX_SIDE, MAX_SIDE))
    clean = Image.new("RGB", picture.size, "white")  # transparent parts become white
    clean.paste(picture, mask=picture.getchannel("A"))
    out = io.BytesIO()
    clean.save(out, "WEBP", quality=80)
    return SimpleUploadedFile(f"{uuid.uuid4().hex}.webp", out.getvalue(), content_type="image/webp")


class PictureFormField(forms.ImageField):
    widget = forms.ClearableFileInput(attrs={"accept": "image/jpeg,image/png,image/webp"})

    def to_python(self, data):
        # before Django's own check: that one opens the file without our size limits and accepts more formats
        return to_webp(data) if isinstance(data, UploadedFile) else super().to_python(data)


class PictureField(models.ImageField):
    """ImageField whose form turns every upload into a small WebP."""

    def formfield(self, **kwargs):
        return super().formfield(**{"form_class": PictureFormField, **kwargs})


def _delete_file(storage, name):
    try:
        storage.delete(name)
    except StorageUnavailable:  # already logged; a forgotten file costs a few KB, the admin's save must not fail
        log.warning("picture %s stays in the bucket", name)


class DeletesOldPicture(models.Model):
    """For models with a PictureField named `upload`: a replaced, cleared or deleted picture leaves the bucket too,
    but only after the database change is final."""

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        old = type(self).objects.filter(pk=self.pk).values_list("upload", flat=True).first() if self.pk else None
        super().save(*args, **kwargs)
        if old and old != self.upload.name:
            storage = self.upload.storage
            transaction.on_commit(lambda: _delete_file(storage, old))


@receiver(post_delete)  # a signal, not delete(): the admin's "delete selected" and cascades do not call delete()
def delete_picture_with_its_row(sender, instance, **kwargs):
    if isinstance(instance, DeletesOldPicture) and instance.upload:
        storage, name = instance.upload.storage, instance.upload.name
        transaction.on_commit(lambda: _delete_file(storage, name))


class PictureAdminMixin:
    """When the bucket does not answer, say so and save nothing, instead of an error page."""

    def changeform_view(self, request, *args, **kwargs):
        try:
            return super().changeform_view(request, *args, **kwargs)
        except StorageUnavailable:
            messages.error(request, "Rasm ombori javob bermadi, hech narsa saqlanmadi. Birozdan keyin qayta urinib "
                                    "ko'ring yoki rasmsiz saqlang.")
            return HttpResponseRedirect(request.get_full_path())
