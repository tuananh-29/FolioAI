from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from portfolio_app.models import User
from .base import StyledFormMixin


class LoginForm(StyledFormMixin, AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].widget.attrs.update({"placeholder": "Tên đăng nhập", "autofocus": True})
        self.fields["password"].widget.attrs.update({"placeholder": "Mật khẩu"})
        self._style_fields()


class RegisterForm(StyledFormMixin, UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email", "first_name", "last_name")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        labels = {
            "username": "Tên đăng nhập", "email": "Email",
            "first_name": "Tên", "last_name": "Họ",
            "password1": "Mật khẩu", "password2": "Nhập lại mật khẩu",
        }
        for name, label in labels.items():
            self.fields[name].label = label
            self.fields[name].widget.attrs["placeholder"] = label
        self.fields["password1"].help_text = ""
        self.fields["password2"].help_text = ""
        self.fields["username"].help_text = ""
        self._style_fields()
