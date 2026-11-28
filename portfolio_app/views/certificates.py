from portfolio_app.forms import CertificateForm
from portfolio_app.models import Certificate
from .crud import make_crud_views

certificate_list, certificate_form, certificate_delete = make_crud_views(
    model=Certificate, form_class=CertificateForm, active="certificates",
    url_prefix="certificate", template_dir="certificates", label="Chứng chỉ",
)
