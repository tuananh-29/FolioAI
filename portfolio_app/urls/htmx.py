from django.urls import path

from portfolio_app import views

urlpatterns = [
    path("htmx/update-settings/", views.update_settings_htmx, name="update_settings_htmx"),
    path("htmx/snapshot/create/", views.create_snapshot_htmx, name="create_snapshot_htmx"),
    path("htmx/snapshot/<int:version_id>/restore/", views.restore_snapshot_htmx, name="restore_snapshot_htmx"),
    path("htmx/ai-review/<int:project_id>/", views.ai_review_project_htmx, name="ai_review_project_htmx"),
    path("htmx/ai-apply/<int:project_id>/", views.apply_ai_suggestion_htmx, name="apply_ai_suggestion_htmx"),
]
