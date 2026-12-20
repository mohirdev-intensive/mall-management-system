"""Promotions of a store or of the whole mall (PRD F7, docs/ARCHITECTURE.md §3).

A promotion is visible only while starts_at <= now <= ends_at. There is no job that switches
expired ones off: every query filters by the current time (PromotionQuerySet.current).
"""
import re

from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q
from django.templatetags.static import static
from django.utils import timezone

from goodbuy.i18n import pick
from stores.models import Store
from stores.pictures import DeletesOldPicture, PictureField, missing_file_message, static_file_exists


class PromotionQuerySet(models.QuerySet):
    def current(self, now=None):
        """Running now, and not attached to a hidden store."""
        now = now or timezone.now()
        return (self.filter(starts_at__lte=now, ends_at__gte=now)
                .filter(Q(store__isnull=True) | Q(store__is_active=True)))


class Promotion(DeletesOldPicture):
    store = models.ForeignKey(Store, on_delete=models.CASCADE, null=True, blank=True, related_name="promotions",
                              help_text="Bo'sh — butun savdo markazi aksiyasi")
    title_uz = models.CharField(max_length=120)
    title_ru = models.CharField(max_length=120, blank=True)
    conditions_uz = models.TextField(blank=True, help_text="Shartlar: nimaga, qancha, kim uchun")
    conditions_ru = models.TextField(blank=True)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    upload = PictureField("rasm yuklash", upload_to="promos", blank=True, default="", db_default="",
                          help_text="JPG, PNG yoki WebP, kamida 600×400 piksel, 10 MB gacha. Bo'sh — do'kon rasmi chiqadi")
    image = models.CharField("demo rasm", max_length=200, blank=True,
                             help_text="Faqat static/ ichidagi demo rasm nomi. Yuklangan rasm bo'lsa, o'sha chiqadi")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = PromotionQuerySet.as_manager()

    class Meta:
        ordering = ["ends_at", "title_uz"]  # the one ending soonest first

    @property
    def title(self):
        """Title in the active language (F9); Russian falls back to Uzbek."""
        return pick(self.title_uz, self.title_ru)

    @property
    def conditions(self):
        return pick(self.conditions_uz, self.conditions_ru)

    def __str__(self):
        return self.title_uz

    def clean(self):
        if self.starts_at and self.ends_at and self.ends_at <= self.starts_at:
            raise ValidationError({"ends_at": "Tugash vaqti boshlanishdan keyin bo'lishi kerak"})
        if self.image and not static_file_exists(self.image):
            raise ValidationError({"image": missing_file_message(self.image)})

    @property
    def is_mall_wide(self):
        return self.store_id is None

    def is_current(self, now=None):
        now = now or timezone.now()
        return self.starts_at <= now <= self.ends_at

    @property
    def photo_url(self):
        """Address of the banner: uploaded, else the demo image, else the store's picture, else None (icon)."""
        if self.upload:
            return self.upload.url
        if self.image and static_file_exists(self.image):
            return static(self.image)
        return self.store.cover_url if self.store_id else None

    @property
    def badge(self):
        """The discount written in the title, for the round sticker: "Krossovkalarga −20%" -> "−20%".
        None when the title has no percent; the sticker then shows the tag icon (no invented number)."""
        m = DISCOUNT.search(self.title)
        return f"−{m.group(1)}%" if m else None

    def progress(self, now=None):
        """Share of the promotion's time already gone, 0–100: the bar under a promotion card."""
        now = now or timezone.now()
        total = (self.ends_at - self.starts_at).total_seconds()
        done = (now - self.starts_at).total_seconds()
        return max(0, min(100, round(100 * done / total))) if total > 0 else 100

    def time_left(self, now=None):
        """(days, hours, minutes) until the end, for the countdown of the featured promotion."""
        seconds = max(0, int((self.ends_at - (now or timezone.now())).total_seconds()))
        days, rest = divmod(seconds, 86400)
        return days, rest // 3600, rest % 3600 // 60


DISCOUNT = re.compile(r"[−–-]\s?(\d{1,2})\s?%")
