from django import forms

from portfolio_app.models import User, Portfolio
from .base import StyledFormMixin


class UserProfileForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = User
        fields = ("first_name", "last_name", "email", "phone", "avatar")
        labels = {
            "first_name": "Tên", "last_name": "Họ", "email": "Email",
            "phone": "Số điện thoại", "avatar": "Ảnh đại diện",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._style_fields()


class PortfolioProfileForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Portfolio
        fields = ("headline", "bio")
        labels = {"headline": "Headline", "bio": "Giới thiệu bản thân"}
        widgets = {"bio": forms.Textarea(attrs={"rows": 6})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._style_fields()
