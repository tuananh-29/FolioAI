from django.urls import path

from portfolio_app import views

urlpatterns = [
    path("ai/", views.assistant_page, name="assistant"),
    path("ai/run/", views.assistant_run_htmx, name="assistant_run"),
    path("ai/apply/", views.assistant_apply_htmx, name="assistant_apply"),
    path("seo/", views.seo_page, name="seo"),
]
