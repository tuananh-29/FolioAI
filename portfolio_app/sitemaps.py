from django.contrib.sitemaps import Sitemap
from .models import Portfolio


class PublishedPortfolioSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return Portfolio.objects.filter(is_published=True).order_by("-updated_at")

    def lastmod(self, obj):
        return obj.updated_at
