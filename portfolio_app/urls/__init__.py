from . import core, htmx, landing, auth, workspace, ai, insights

urlpatterns = (
    core.urlpatterns
    + htmx.urlpatterns
    + landing.urlpatterns
    + auth.urlpatterns
    + workspace.urlpatterns
    + ai.urlpatterns
    + insights.urlpatterns
)
