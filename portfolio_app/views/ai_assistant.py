from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.views.decorators.http import require_POST

from portfolio_app.forms import AssistantForm
from portfolio_app.services import AssistantUnavailable, create_snapshot, run_assistant
from .common import page_context


@login_required
def assistant_page(request):
    """Trang AI Assistant. Có thể nhận ?q=...&mode=... từ ô nhập ở Landing Page."""
    initial = {"prompt": request.GET.get("q", ""), "mode": request.GET.get("mode", "free")}
    form = AssistantForm(initial=initial)
    return render(request, "ai_assistant/index.html", page_context(request, "assistant", form=form))


@login_required
@require_POST
def assistant_run_htmx(request):
    portfolio = request.user.portfolio
    form = AssistantForm(request.POST)
    ctx = {"portfolio": portfolio}
    if form.is_valid():
        mode = form.cleaned_data["mode"]
        try:
            ctx["result"] = run_assistant(portfolio, form.cleaned_data["prompt"], mode)
            ctx["mode"] = mode
        except AssistantUnavailable as exc:
            ctx["error"] = str(exc)
    else:
        ctx["error"] = "Vui lòng nhập yêu cầu."
    return render(request, "ai_assistant/partials/result.html", ctx)


@login_required
@require_POST
def assistant_apply_htmx(request):
    """Áp dụng kết quả vào Headline hoặc Bio (tự tạo Snapshot trước)."""
    portfolio = request.user.portfolio
    target = request.POST.get("target")
    text = (request.POST.get("text") or "").strip()
    if target not in ("headline", "bio") or not text:
        return render(request, "ai_assistant/partials/applied.html", {"error": "Không có nội dung để áp dụng."})
    create_snapshot(portfolio, version_name="Backup trước khi áp dụng AI Assistant")
    if target == "headline":
        portfolio.headline = text[:255]
    else:
        portfolio.bio = text
    portfolio.save()
    return render(request, "ai_assistant/partials/applied.html", {"target": target})
