"""URL gốc của dự án (giữ nguyên)."""
from django.contrib.sitemaps.views import sitemap
from django.urls import path

from portfolio_app import views
from portfolio_app.sitemaps import PublishedPortfolioSitemap

sitemaps = {"portfolios": PublishedPortfolioSitemap}

urlpatterns = [
    path("", views.workspace_dashboard, name="workspace_dashboard"),
    path("preview-frame/", views.internal_preview_view, name="internal_preview_view"),
    path("u/<slug:slug>/", views.public_portfolio_detail, name="public_portfolio"),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="django.contrib.sitemaps.views.sitemap"),
]
