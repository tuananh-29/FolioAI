import uuid
from django.db import models
from django.urls import reverse
from django.utils.text import slugify

from .user import User


def default_privacy_settings():
    return {
        "show_email": True,
        "show_phone": False,
        "show_certificates": True,
        "show_analytics_badge": False,
    }


class Portfolio(models.Model):
    THEME_CHOICES = [
        ("theme_1", "Theme 1 - Minimalist Clean"),
        ("theme_2", "Theme 2 - Modern Developer"),
        ("theme_3", "Theme 3 - Creative Bento"),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="portfolio")
    slug = models.SlugField(max_length=120, unique=True, db_index=True)
    headline = models.CharField(max_length=255, blank=True, default="Software Engineer")
    bio = models.TextField(blank=True)

    template_choice = models.CharField(max_length=20, choices=THEME_CHOICES, default="theme_1")
    is_published = models.BooleanField(default=False)
    privacy_settings = models.JSONField(default=default_privacy_settings)

    meta_title = models.CharField(max_length=100, blank=True)
    meta_description = models.CharField(max_length=255, blank=True)
    seo_keywords = models.CharField(max_length=255, blank=True)
    og_image_url = models.URLField(blank=True, default="https://images.unsplash.com/photo-1555066931-4365d14bab8c?w=1200")

    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.user.username) or "portfolio"
            slug = base_slug
            while Portfolio.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{uuid.uuid4().hex[:6]}"
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("public_portfolio", kwargs={"slug": self.slug})

    def __str__(self):
        return f"{self.user.username} ({self.slug})"
