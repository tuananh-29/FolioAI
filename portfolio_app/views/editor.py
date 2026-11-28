from django.shortcuts import render

from portfolio_app.services import calculate_seo_score
from .common import page_context


def editor_workspace(request):
    """Portfolio Editor: cài đặt nhanh + xem trước trực tiếp (iframe) + AI Review."""
    ctx = page_context(request, "editor")
    portfolio = ctx["portfolio"]
    ctx.update(
        projects=portfolio.projects.all(),
        seo_report=calculate_seo_score(portfolio),
    )
    return render(request, "editor/workspace.html", ctx)
