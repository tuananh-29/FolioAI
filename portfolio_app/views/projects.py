from portfolio_app.forms import ProjectForm
from portfolio_app.models import Project
from .crud import make_crud_views

project_list, project_form, project_delete = make_crud_views(
    model=Project, form_class=ProjectForm, active="projects",
    url_prefix="project", template_dir="projects", label="Dự án",
)
