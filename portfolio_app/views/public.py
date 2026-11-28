from django.http import Http404
from django.shortcuts import get_object_or_404, render
from django.views.decorators.clickjacking import xframe_options_sameorigin

from portfolio_app.models import PageView, Portfolio
from .common import build_portfolio_context, get_active_portfolio


@xframe_options_sameorigin
def internal_preview_view(request):
    portfolio = get_active_portfolio(request)
    theme = request.GET.get("theme")  # dùng cho Template Gallery
    if theme not in dict(Portfolio.THEME_CHOICES):
        theme = portfolio.template_choice
    portfolio_data = build_portfolio_context(portfolio, is_public_view=True)
    return render(request, f"themes/{theme}.html", {"portfolio_data": portfolio_data})


def public_portfolio_detail(request, slug):
    portfolio = get_object_or_404(
        Portfolio.objects.select_related("user").prefetch_related("projects", "skills", "certificates"),
        slug=slug,
    )
    if not portfolio.is_published and request.user != portfolio.user:
        raise Http404("Portfolio này hiện đang ở chế độ Nháp (Chưa xuất bản).")

    PageView.objects.create(
        portfolio=portfolio,
        viewer_ip=request.META.get("REMOTE_ADDR", "127.0.0.1"),
        user_agent=request.META.get("HTTP_USER_AGENT", "")[:250],
    )
    portfolio_data = build_portfolio_context(portfolio, is_public_view=True)
    return render(request, f"themes/{portfolio.template_choice}.html", {"portfolio_data": portfolio_data})
