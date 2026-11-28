"""Các endpoint HTMX gốc (giữ nguyên URL và tên view)."""
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from portfolio_app.models import Portfolio, Project
from portfolio_app.services import (
    calculate_seo_score,
    create_snapshot,
    restore_snapshot,
    run_gemini_portfolio_review,
)
from .common import get_active_portfolio


@require_POST
def update_settings_htmx(request):
    portfolio = get_active_portfolio(request)
    theme = request.POST.get("template_choice")
    if theme in dict(Portfolio.THEME_CHOICES):
        portfolio.template_choice = theme

    portfolio.is_published = request.POST.get("is_published") == "on"
    portfolio.privacy_settings = {
        **(portfolio.privacy_settings or {}),
        "show_email": request.POST.get("show_email") == "on",
        "show_phone": request.POST.get("show_phone") == "on",
        "show_certificates": request.POST.get("show_certificates") == "on",
    }
    portfolio.save()

    response = HttpResponse(status=204)
    response["HX-Trigger"] = "reloadPreview"
    return response


@require_POST
def create_snapshot_htmx(request):
    portfolio = get_active_portfolio(request)
    name = request.POST.get("version_name") or f"Snapshot lúc {timezone.now().strftime('%H:%M:%S')}"
    create_snapshot(portfolio, version_name=name)
    limit = None if request.POST.get("all") else 8
    versions = portfolio.versions.all()
    return render(
        request,
        "editor/partials/version_list.html",
        {"versions": versions[:limit] if limit else versions},
    )


@require_POST
def restore_snapshot_htmx(request, version_id):
    portfolio = get_active_portfolio(request)
    restore_snapshot(version_id=version_id, user=portfolio.user)
    response = HttpResponse(status=204)
    response["HX-Refresh"] = "true"
    return response


@require_POST
def ai_review_project_htmx(request, project_id):
    portfolio = get_active_portfolio(request)
    project = get_object_or_404(Project, id=project_id, portfolio=portfolio)
    ai_suggestion = run_gemini_portfolio_review(project, portfolio)
    return render(
        request,
        "editor/partials/ai_suggestion_box.html",
        {"project": project, "ai": ai_suggestion},
    )


@require_POST
def apply_ai_suggestion_htmx(request, project_id):
    portfolio = get_active_portfolio(request)
    project = get_object_or_404(Project, id=project_id, portfolio=portfolio)

    create_snapshot(portfolio, version_name="Backup trước khi áp dụng AI")

    project.description = request.POST.get("improved_description", project.description)
    project.image_alt = request.POST.get("suggested_image_alt", project.image_alt)
    if not project.demo_url:
        project.demo_url = "https://demo-portfolio-project.vercel.app"
    project.save()

    portfolio.headline = request.POST.get("suggested_headline", portfolio.headline)
    portfolio.meta_title = request.POST.get("suggested_meta_title", portfolio.meta_title)
    portfolio.meta_description = request.POST.get("suggested_meta_description", portfolio.meta_description)
    portfolio.seo_keywords = request.POST.get("suggested_keywords", portfolio.seo_keywords)
    portfolio.save()

    seo_report = calculate_seo_score(portfolio)
    response = render(
        request,
        "editor/partials/seo_score_panel.html",
        {"portfolio": portfolio, "seo_report": seo_report, "just_upgraded": True},
    )
    response["HX-Trigger"] = "reloadPreview"
    return response
