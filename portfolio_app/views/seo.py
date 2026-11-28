from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from portfolio_app.forms import SeoForm
from portfolio_app.services import calculate_seo_score
from .common import page_context


@login_required
def seo_page(request):
    """AI Review & tối ưu SEO. Dùng lại các endpoint HTMX ai-review / ai-apply cũ."""
    portfolio = request.user.portfolio
    form = SeoForm(request.POST or None, instance=portfolio)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Đã lưu thông tin SEO.")
        return redirect("seo")
    ctx = page_context(
        request, "seo", form=form,
        seo_report=calculate_seo_score(portfolio),
        projects=portfolio.projects.all(),
    )
    return render(request, "seo/index.html", ctx)
