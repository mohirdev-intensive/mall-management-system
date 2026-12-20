"""Mall data: floors, categories and stores (docs/ARCHITECTURE.md §3).

Texts have an Uzbek column and a Russian one (F9); Russian falls back to Uzbek. Uzbek Cyrillic is never
stored: search turns it into Latin (stores/search.py, ARCHITECTURE.md §3).
"""
from xml.etree.ElementTree import ParseError

from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.db import models
from django.templatetags.static import static
from django.urls import reverse

from goodbuy.i18n import pick

from .floormap import load as load_plan
from .hours import is_open
from .pictures import DeletesOldPicture, PictureField, missing_file_message, static_file_exists

ICON_CHOICES = [  # keys of the stroke icons in templates/partials/icon.html (same shapes as the banner)
    ("kiyim", "Kiyim"), ("poyabzal", "Poyabzal"), ("texnika", "Texnika"), ("kafe", "Kafe"),
    ("sovg'a", "Sovg'a"), ("go'zallik", "Go'zallik"), ("bolalar", "Bolalar"), ("sumka", "Sumka"),
]

zone_id_validator = RegexValidator(r"^f\d+-[a-z0-9-]+$", "Format: f<qavat>-<nom>, masalan f1-a12")
telegram_validator = RegexValidator(r"^[A-Za-z0-9_]{5,32}$", "Telegram username, @ belgisisiz (5–32 belgi)")
phone_validator = RegexValidator(r"^\+?[0-9 ()-]{7,20}$", "Masalan: +998 71 000 00 00")


class Floor(models.Model):
    number = models.PositiveSmallIntegerField(unique=True)
    name = models.CharField(max_length=60, help_text="O'zbekcha, masalan 1-qavat")
    name_ru = models.CharField(max_length=60, blank=True, help_text="Ruscha, masalan 1-й этаж")
    svg = models.CharField(max_length=100, help_text="static/ ichidagi fayl, masalan floors/floor-1.svg")

    class Meta:
        ordering = ["number"]

    def __str__(self):
        return self.name

    def clean(self):
        """Without a readable plan the map, the rent page and the bot's rent answer cannot work at all."""
        if not self.svg:
            return
        try:
            zones = load_plan(self.svg).zones
        except (OSError, ParseError, ValueError, TypeError):  # no file, not an SVG, not text, a shop without size
            raise ValidationError({"svg": missing_file_message(self.svg)})
        if not zones:
            raise ValidationError({"svg": f"static/{self.svg} faylida do'kon zonalari yo'q."})

    @property
    def label(self):
        """Floor name in the active language (F9)."""
        return pick(self.name, self.name_ru)


class Category(models.Model):
    slug = models.SlugField(unique=True)
    name_uz = models.CharField(max_length=60)
    name_ru = models.CharField(max_length=60, blank=True)
    synonyms = models.TextField(blank=True, help_text="Vergul bilan: obuv, poyabzal, туфли, krossovka")
    icon = models.CharField(max_length=20, choices=ICON_CHOICES)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "name_uz"]
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name_uz

    @property
    def name(self):
        """Category name in the active language (F9)."""
        return pick(self.name_uz, self.name_ru)

    def synonym_list(self):
        return [s.strip() for s in self.synonyms.split(",") if s.strip()]

    @property
    def photo(self):
        """Static path of the category's demo photo, or None (then templates show the icon).

        Only slugs listed in CATEGORY_PHOTOS have a file, so a category added in the admin
        never points at a missing image.
        """
        return f"img/cat/{self.slug}.webp" if self.slug in CATEGORY_PHOTOS else None


# demo photos in static/img/cat/ (credits: static/img/CREDITS.md)
CATEGORY_PHOTOS = {"kiyim", "oyoq-kiyim", "texnika", "kafe", "sovga", "gozallik", "bolalar", "sumka"}


class StoreQuerySet(models.QuerySet):
    def active(self):
        return self.filter(is_active=True)


class Store(DeletesOldPicture):
    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=80)
    floor = models.ForeignKey(Floor, on_delete=models.PROTECT, related_name="stores")
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="stores")
    description_uz = models.TextField(blank=True)
    description_ru = models.TextField(blank=True)
    sells = models.TextField(blank=True, help_text="Nima sotadi, vergul bilan: krossovka, etik, sport kiyim")
    sells_ru = models.TextField(blank=True, help_text="Ruscha, faqat ko'rsatish uchun: кроссовки, сапоги")
    zone_id = models.CharField(max_length=30, unique=True, validators=[zone_id_validator],
                               help_text="Qavat SVG sidagi zona id si")
    phone = models.CharField(max_length=20, blank=True, validators=[phone_validator])
    telegram = models.CharField(max_length=32, blank=True, validators=[telegram_validator])
    opens_at = models.TimeField()
    closes_at = models.TimeField()
    # db_default: the previous version of the code, which does not know this column, can still add rows (rollback)
    upload = PictureField("rasm yuklash", upload_to="stores", blank=True, default="", db_default="",
                          help_text="JPG, PNG yoki WebP, kamida 600×400 piksel, 10 MB gacha. Bo'sh — kategoriya rasmi chiqadi")
    photo = models.CharField("demo rasm", max_length=200, blank=True,
                             help_text="Faqat static/ ichidagi demo rasm nomi. Yuklangan rasm bo'lsa, o'sha chiqadi")
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = StoreQuerySet.as_manager()

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    @property
    def description(self):
        return pick(self.description_uz, self.description_ru)

    @property
    def sells_text(self):
        return pick(self.sells, self.sells_ru)

    def clean(self):
        """F11: the zone must be a shop on this store's floor plan, or the map would show nothing or the wrong floor.
        The photo must exist."""
        if self.photo and not static_file_exists(self.photo):
            raise ValidationError({"photo": missing_file_message(self.photo)})
        if not self.zone_id or not self.floor_id:
            return
        try:
            zones = load_plan(self.floor.svg).zones
        except (OSError, ParseError):
            raise ValidationError({"floor": f"Qavat rejasi topilmadi yoki buzilgan: {self.floor.svg}"})
        if self.zone_id not in zones:
            raise ValidationError({"zone_id": f"{self.floor} rejasida {self.zone_id} zonasi yo'q."})

    def get_absolute_url(self):
        return reverse("store_detail", args=[self.slug])

    def is_open(self, now=None):
        return is_open(self.opens_at, self.closes_at, now)

    @property
    def cover_url(self):
        """Address of the store's picture: uploaded, else the demo photo, else the category's, else None (icon)."""
        if self.upload:
            return self.upload.url
        path = self.photo if self.photo and static_file_exists(self.photo) else self.category.photo
        return static(path) if path else None
