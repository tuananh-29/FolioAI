from django import forms

from portfolio_app.models import Project, Skill, Certificate
from .base import StyledFormMixin


class ProjectForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Project
        fields = ("title", "description", "tech_stack", "image", "image_alt", "demo_url", "source_url", "order")
        labels = {
            "title": "Tên dự án", "description": "Mô tả (nên có số liệu: %, ms, người dùng)",
            "tech_stack": "Tech stack", "image": "Ảnh dự án", "image_alt": "Thẻ Alt ảnh (SEO)",
            "demo_url": "Link demo", "source_url": "Link source code", "order": "Thứ tự hiển thị",
        }
        widgets = {"description": forms.Textarea(attrs={"rows": 5})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._style_fields()


class SkillForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Skill
        fields = ("name", "category", "proficiency")
        labels = {"name": "Tên kỹ năng", "category": "Nhóm", "proficiency": "Mức thành thạo (0-100)"}
        widgets = {"proficiency": forms.NumberInput(attrs={"min": 0, "max": 100})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._style_fields()

    def clean_proficiency(self):
        value = self.cleaned_data["proficiency"]
        if not 0 <= value <= 100:
            raise forms.ValidationError("Giá trị phải từ 0 đến 100.")
        return value


class CertificateForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Certificate
        fields = ("name", "issuer", "issue_date", "credential_url")
        labels = {
            "name": "Tên chứng chỉ", "issuer": "Đơn vị cấp",
            "issue_date": "Ngày cấp", "credential_url": "Link xác thực",
        }
        widgets = {"issue_date": forms.DateInput(attrs={"type": "date"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._style_fields()
