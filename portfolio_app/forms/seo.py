from django import forms

from portfolio_app.models import Portfolio
from .base import StyledFormMixin


class SeoForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Portfolio
        fields = ("meta_title", "meta_description", "seo_keywords", "og_image_url")
        labels = {
            "meta_title": "Meta Title (30-60 ký tự)",
            "meta_description": "Meta Description (120-160 ký tự)",
            "seo_keywords": "Từ khóa (cách nhau bằng dấu phẩy, tối thiểu 3)",
            "og_image_url": "Ảnh chia sẻ (OG image URL)",
        }
        widgets = {"meta_description": forms.Textarea(attrs={"rows": 3})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._style_fields()
