from datetime import timedelta

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone

from portfolio_app.models import PageView
from .common import page_context
from .dashboard import daily_views


@login_required
def analytics_page(request):
    portfolio = request.user.portfolio
    labels, values, total_30d = daily_views(portfolio, days=30)
    now = timezone.now()
    qs = PageView.objects.filter(portfolio=portfolio)
    ctx = page_context(
        request, "analytics",
        chart_labels_json=labels, chart_values_json=values,
        total_all=qs.count(),
        total_30d=total_30d,
        total_7d=qs.filter(viewed_at__gte=now - timedelta(days=7)).count(),
        unique_ips=qs.values("viewer_ip").distinct().count(),
        recent=qs.order_by("-viewed_at")[:10],
    )
    return render(request, "analytics/index.html", ctx)
