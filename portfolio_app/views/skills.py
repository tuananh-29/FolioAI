from portfolio_app.forms import SkillForm
from portfolio_app.models import Skill
from .crud import make_crud_views

skill_list, skill_form, skill_delete = make_crud_views(
    model=Skill, form_class=SkillForm, active="skills",
    url_prefix="skill", template_dir="skills", label="Kỹ năng",
)
