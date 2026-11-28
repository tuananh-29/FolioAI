from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from portfolio_app.models import Portfolio
from .common import page_context

THEME_NOTES = {
    "theme_1": "Bố cục một cột, nhiều khoảng trắng. Hợp CV và hồ sơ ứng tuyển.",
    "theme_2": "Giao diện tối kiểu terminal, nhấn mạnh kỹ năng kỹ thuật.",
    "theme_3": "Bento grid nhiều khối, hợp hồ sơ sáng tạo.",
}


@login_required
def template_gallery(request):
    themes = [
        {"code": code, "label": label, "note": THEME_NOTES.get(code, "")}
        for code, label in Portfolio.THEME_CHOICES
    ]
    return render(request, "templates_gallery/index.html", page_context(request, "gallery", themes=themes))


@login_required
@require_POST
def apply_template(request):
    portfolio = request.user.portfolio
    theme = request.POST.get("template_choice")
    if theme in dict(Portfolio.THEME_CHOICES):
        portfolio.template_choice = theme
        portfolio.save(update_fields=["template_choice", "updated_at"])
        messages.success(request, "Đã đổi template. Dữ liệu của bạn được giữ nguyên.")
    return redirect("template_gallery")
