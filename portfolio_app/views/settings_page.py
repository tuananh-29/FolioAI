from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.shortcuts import redirect, render

from .common import page_context


@login_required
def settings_page(request):
    password_form = PasswordChangeForm(request.user, request.POST or None)
    if request.method == "POST" and password_form.is_valid():
        user = password_form.save()
        update_session_auth_hash(request, user)
        messages.success(request, "Đã đổi mật khẩu.")
        return redirect("settings")
    for field in password_form.fields.values():
        field.widget.attrs["class"] = "input"
    return render(request, "settings/index.html", page_context(request, "settings", password_form=password_form))
