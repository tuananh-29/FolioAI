import json
from datetime import timedelta

from django.db.models import Count
from django.db.models.functions import TruncDate
from django.shortcuts import render
from django.utils import timezone

from portfolio_app.models import PageView
from portfolio_app.services import calculate_seo_score
from .common import page_context


def workspace_dashboard(request):
    """URL gốc "/" (giữ nguyên). Tổng quan portfolio."""
    ctx = page_context(request, "dashboard")
    portfolio = ctx["portfolio"]
    now = timezone.now()
    views_30d = PageView.objects.filter(portfolio=portfolio, viewed_at__gte=now - timedelta(days=30)).count()
    views_7d = PageView.objects.filter(portfolio=portfolio, viewed_at__gte=now - timedelta(days=7)).count()
    ctx.update(
        seo_report=calculate_seo_score(portfolio),
        projects=portfolio.projects.all()[:5],
        project_count=portfolio.projects.count(),
        skill_count=portfolio.skills.count(),
        certificate_count=portfolio.certificates.count(),
        versions=portfolio.versions.all()[:5],
        views_30d=views_30d,
        views_7d=views_7d,
    )
    return render(request, "dashboard/index.html", ctx)


def daily_views(portfolio, days=30):
    since = timezone.now() - timedelta(days=days)
    rows = (
        PageView.objects.filter(portfolio=portfolio, viewed_at__gte=since)
        .annotate(date=TruncDate("viewed_at"))
        .values("date")
        .annotate(count=Count("id"))
        .order_by("date")
    )
    labels = [r["date"].strftime("%d/%m") for r in rows]
    values = [r["count"] for r in rows]
    return json.dumps(labels), json.dumps(values), sum(values)
