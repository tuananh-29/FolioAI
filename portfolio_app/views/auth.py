from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render

from portfolio_app.forms import LoginForm, RegisterForm


class FolioLoginView(LoginView):
    template_name = "auth/login.html"
    authentication_form = LoginForm
    redirect_authenticated_user = True


class FolioLogoutView(LogoutView):
    next_page = "landing"


def register_view(request):
    if request.user.is_authenticated:
        return redirect("workspace_dashboard")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()  # signal tự tạo Portfolio rỗng
        login(request, user)
        messages.success(request, "Tạo tài khoản thành công. Hãy hoàn thiện hồ sơ của bạn.")
        return redirect("profile")
    return render(request, "auth/register.html", {"form": form})
