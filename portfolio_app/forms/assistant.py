from django import forms

from .base import StyledFormMixin

MODE_CHOICES = [
    ("headline", "Viết lại headline"),
    ("bio", "Viết lại phần giới thiệu"),
    ("free", "Yêu cầu tự do"),
]


class AssistantForm(StyledFormMixin, forms.Form):
    mode = forms.ChoiceField(choices=MODE_CHOICES, initial="free", label="Chế độ")
    prompt = forms.CharField(
        label="Yêu cầu", max_length=2000,
        widget=forms.Textarea(attrs={"rows": 4, "placeholder": "Mô tả điều bạn muốn AI giúp…"}),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._style_fields()
