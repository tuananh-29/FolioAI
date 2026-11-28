from .common import get_active_portfolio, build_portfolio_context
from .landing import landing_page
from .auth import FolioLoginView, FolioLogoutView, register_view
from .dashboard import workspace_dashboard
from .editor import editor_workspace
from .public import internal_preview_view, public_portfolio_detail
from .profile import profile_view
from .projects import project_list, project_form, project_delete
from .skills import skill_list, skill_form, skill_delete
from .certificates import certificate_list, certificate_form, certificate_delete
from .ai_assistant import assistant_page, assistant_run_htmx, assistant_apply_htmx
from .seo import seo_page
from .templates_gallery import template_gallery, apply_template
from .analytics import analytics_page
from .versions import version_history
from .settings_page import settings_page
from .htmx import (
    update_settings_htmx, create_snapshot_htmx, restore_snapshot_htmx,
    ai_review_project_htmx, apply_ai_suggestion_htmx,
)
