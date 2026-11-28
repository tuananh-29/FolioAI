from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from portfolio_app.forms import PortfolioProfileForm, UserProfileForm
from .common import page_context


@login_required
def profile_view(request):
    portfolio = request.user.portfolio
    user_form = UserProfileForm(request.POST or None, request.FILES or None, instance=request.user, prefix="u")
    portfolio_form = PortfolioProfileForm(request.POST or None, instance=portfolio, prefix="p")
    if request.method == "POST" and user_form.is_valid() and portfolio_form.is_valid():
        user_form.save()
        portfolio_form.save()
        messages.success(request, "Đã lưu thông tin cá nhân.")
        return redirect("profile")
    ctx = page_context(request, "profile", user_form=user_form, portfolio_form=portfolio_form)
    return render(request, "profile/index.html", ctx)
