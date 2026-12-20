"""Stage 3-6: pictures uploaded in the admin. Files stay in memory here (settings.STORAGES); the bucket's own
calls are checked with a fake client, so no test reaches the real bucket."""
import io
from datetime import timedelta
from unittest import mock

from botocore.exceptions import ConnectTimeoutError
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import connection
from django.test import SimpleTestCase, TestCase, override_settings
from django.utils import timezone
from PIL import Image

from goodbuy.hosting import unquoted
from promos.models import Promotion
from stores import pictures, storage
from stores.models import Store
from stores.pictures import to_webp

User = get_user_model()


def photo(size=(2000, 1000), kind="JPEG", color="red", mode="RGB", **save):
    out = io.BytesIO()
    Image.new(mode, size, color).save(out, kind, **save)
    return SimpleUploadedFile("DSC_0001." + kind.lower(), out.getvalue(), content_type="image/" + kind.lower())


def opened(upload):
    upload.seek(0)
    return Image.open(io.BytesIO(upload.read()))


class ConvertTests(SimpleTestCase):
    def test_a_big_photo_becomes_a_small_webp_with_a_random_name(self):
        result = to_webp(photo())
        image = opened(result)
        self.assertEqual((image.format, image.size), ("WEBP", (1440, 720)))
        self.assertRegex(result.name, r"^[0-9a-f]{32}\.webp$")  # nothing of the original name

    def test_location_is_removed_and_rotation_applied(self):
        exif = Image.Exif()
        exif[0x0112] = 6                                # "turn me by 90 degrees"
        exif.get_ifd(0x8825)[2] = (41.0, 18.0, 0.0)     # GPS latitude
        source = photo((900, 600), exif=exif)
        self.assertTrue(opened(source).getexif().get_ifd(0x8825))  # the test photo really has it
        result = opened(to_webp(source))
        self.assertEqual(result.size, (600, 375))  # turned upright, then cropped; unturned it would be 900 wide
        self.assertFalse(dict(result.getexif()))
        self.assertNotIn("exif", result.info)

    def test_transparent_parts_become_white(self):
        pixel = opened(to_webp(photo((900, 600), "PNG", (0, 0, 0, 0), "RGBA"))).convert("RGB").getpixel((450, 300))
        self.assertTrue(all(v > 250 for v in pixel), pixel)

    def test_a_thumbnail_is_refused_with_its_size(self):
        """The developer's first live upload was 194x242 and looked blurred (2026-12-21)."""
        for size in [(194, 242), (599, 900), (900, 399)]:
            with self.assertRaisesMessage(ValidationError, f"{size[0]}×{size[1]}"):
                to_webp(photo(size))
        self.assertEqual(opened(to_webp(photo((600, 400)))).size, (600, 375))

    def test_an_upright_photo_is_cropped_around_its_sharp_part(self):
        for top in (0, 500, 1000):  # the subject at the top, in the middle, at the bottom
            source = Image.new("RGB", (1200, 1600), "white")
            for x in range(0, 1200, 60):
                source.paste("red", (x, top + 50, x + 30, top + 550))
            out = io.BytesIO()
            source.save(out, "PNG")
            image = opened(to_webp(SimpleUploadedFile("a.png", out.getvalue()))).convert("RGB")
            self.assertEqual(image.size, (1200, 750))
            reds = sum(image.getpixel((15, y))[1] < 100 for y in range(750))
            self.assertGreater(reds, 490, top)  # all 500 rows of the subject, give or take the edges

    def test_a_plain_photo_is_cropped_in_the_middle_and_a_wide_one_is_not(self):
        source = Image.new("RGB", (1000, 1000), "white")
        source.paste((250, 250, 250), (0, 0, 1000, 1000))
        self.assertEqual(pictures._crop_to_frame(source).size, (1000, 625))
        self.assertEqual(opened(to_webp(photo((2000, 1000)))).size, (1440, 720))

    def test_bad_files_are_refused(self):
        gif = photo((10, 10), "GIF")
        cut = photo((600, 600), "PNG", color="blue")
        cut = SimpleUploadedFile("a.png", cut.read()[:200])
        for bad in [SimpleUploadedFile("a.jpg", b"<script>alert(1)</script>"), SimpleUploadedFile("a.svg", b"<svg/>"),
                    SimpleUploadedFile("a.jpg", b""), gif, cut]:
            with self.assertRaises(ValidationError):
                to_webp(bad)

    def test_too_big_files_are_refused_before_they_are_unpacked(self):
        with mock.patch.object(pictures, "MAX_BYTES", 100), self.assertRaises(ValidationError):
            to_webp(photo())
        with mock.patch.object(pictures, "MAX_PIXELS_OTHER", 99), \
                mock.patch.object(pictures.ImageOps, "exif_transpose") as unpack, self.assertRaises(ValidationError):
            to_webp(photo((10, 10), "PNG"))
        unpack.assert_not_called()


class AdminUploadTests(TestCase):
    fixtures = ["demo"]

    def setUp(self):
        self.client.force_login(User.objects.create_superuser("admin", "a@example.com", "test-only-pass"))
        self.store = Store.objects.get(slug="nova-shoes")

    def save(self, **changes):
        s = self.store
        data = {"slug": s.slug, "name": s.name, "floor": s.floor_id, "category": s.category_id, "zone_id": s.zone_id,
                "opens_at": "10:00", "closes_at": "22:00", "is_active": "on", **changes}
        with self.captureOnCommitCallbacks(execute=True):
            response = self.client.post(f"/admin/stores/store/{s.pk}/change/", data, follow=True)
        s.refresh_from_db()
        return response

    def test_uploaded_picture_shows_on_the_site(self):
        self.save(upload=photo())
        self.assertRegex(self.store.upload.name, r"^stores/[0-9a-f]{32}\.webp$")
        self.assertContains(self.client.get("/stores/nova-shoes/"), self.store.upload.url)

    def test_a_replaced_or_cleared_picture_leaves_the_storage(self):
        self.save(upload=photo())
        first = self.store.upload.name
        self.save(upload=photo(color="blue"))
        second = self.store.upload.name
        self.assertFalse(default_storage.exists(first))
        self.assertTrue(default_storage.exists(second))
        self.save(name="Nova")  # saving other fields keeps it
        self.assertEqual(self.store.upload.name, second)
        self.assertTrue(default_storage.exists(second))
        self.save(**{"upload-clear": "on"})
        self.assertFalse(self.store.upload)
        self.assertFalse(default_storage.exists(second))
        self.assertTrue(self.store.cover_url.startswith("/static/"))  # back to the demo picture

    def test_pictures_go_with_the_store_and_its_promotions(self):
        self.save(upload=photo())
        now = timezone.now()
        promo = Promotion.objects.create(store=self.store, title_uz="Sinov", starts_at=now,
                                         ends_at=now + timedelta(days=1), upload=ContentFile(b"x", "p.webp"))
        names = [self.store.upload.name, promo.upload.name]
        self.assertTrue(all(map(default_storage.exists, names)))
        with self.captureOnCommitCallbacks(execute=True):
            Store.objects.filter(pk=self.store.pk).delete()  # like the admin's "delete selected"
        self.assertFalse(any(map(default_storage.exists, names)))

    def test_a_file_that_is_not_a_picture_is_a_form_error(self):
        response = self.save(upload=SimpleUploadedFile("a.jpg", b"not a picture", content_type="image/jpeg"))
        self.assertIn("upload", response.context["adminform"].form.errors)
        self.assertFalse(self.store.upload)

    def test_a_silent_bucket_is_a_message_not_an_error_page(self):
        with mock.patch.object(type(default_storage._wrapped), "_save", side_effect=storage.StorageUnavailable("x")):
            response = self.save(name="Boshqa nom", upload=photo())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Rasm ombori javob bermadi")
        self.assertEqual(self.store.name, "Nova Shoes")  # nothing half-saved

    def test_the_previous_version_of_the_code_can_still_add_rows(self):
        """build.sh: the old code keeps running during a deploy and after a rollback; it does not send `upload`."""
        with connection.cursor() as cursor:
            cursor.execute("INSERT INTO promos_promotion (title_uz, title_ru, conditions_uz, conditions_ru, starts_at, "
                           "ends_at, image, created_at, updated_at) VALUES ('Eski', '', '', '', now(), now(), '', now(), now())")
        self.assertEqual(Promotion.objects.get(title_uz="Eski").upload.name, "")

    def test_promotion_picture_wins_over_the_store_picture(self):
        now = timezone.now()
        promo = Promotion(store=self.store, title_uz="Sinov", starts_at=now, ends_at=now + timedelta(days=1))
        self.assertEqual(promo.photo_url, self.store.cover_url)
        promo.upload = "promos/a.webp"
        self.assertTrue(promo.photo_url.endswith("promos/a.webp"))


SET = {"MEDIA_ENDPOINT": "https://files.example", "MEDIA_BUCKET": "goodbuy", "MEDIA_KEY_ID": "k",
       "MEDIA_SECRET": "s", "MEDIA_REGION": "eu-central-1"}


@override_settings(**SET)
class BucketTests(SimpleTestCase):
    def test_save_delete_and_address(self):
        bucket = storage.BucketStorage()
        with mock.patch.object(storage, "_client") as client:
            name = bucket.save("stores/a.webp", ContentFile(b"data"))
            bucket.delete(name)
        client().put_object.assert_called_once_with(
            Bucket="goodbuy", Key="stores/a.webp", Body=b"data", ContentType="image/webp",
            CacheControl=storage.CACHE_CONTROL)
        client().delete_object.assert_called_once_with(Bucket="goodbuy", Key="stores/a.webp")
        self.assertEqual(bucket.url(name), "https://files.example/goodbuy/stores/a.webp")

    def test_network_failure_and_missing_settings_have_one_error(self):
        with mock.patch.object(storage, "_client") as client, self.assertLogs("stores.storage", "ERROR"):
            client().put_object.side_effect = ConnectTimeoutError(endpoint_url="https://files.example")
            with self.assertRaises(storage.StorageUnavailable):
                storage.BucketStorage().save("a.webp", ContentFile(b"x"))
        for address in ['"https://files.example"', "files.example", "AWS_ENDPOINT_URL_S3=https://files.example"]:
            storage._client.cache_clear()
            self.addCleanup(storage._client.cache_clear)
            with override_settings(MEDIA_ENDPOINT=address), self.assertLogs("stores.storage", "ERROR"), \
                    self.assertRaises(storage.StorageUnavailable):  # was an error 500 on the live site, 2026-12-20
                storage.BucketStorage().save("a.webp", ContentFile(b"x"))
        with override_settings(MEDIA_SECRET=""), self.assertRaises(storage.StorageUnavailable):
            storage.BucketStorage().save("a.webp", ContentFile(b"x"))

    def test_quotes_pasted_with_a_setting_are_dropped(self):
        for raw in ['"abc"', "'abc'", ' "abc" ', "abc"]:
            self.assertEqual(unquoted(raw), "abc")
        self.assertEqual([unquoted(v) for v in ("", '"', 'a"b"')], ["", '"', 'a"b"'])
