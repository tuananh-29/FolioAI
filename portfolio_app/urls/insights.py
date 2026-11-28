from django.urls import path

from portfolio_app import views

urlpatterns = [
    path("gallery/", views.template_gallery, name="template_gallery"),
    path("gallery/apply/", views.apply_template, name="apply_template"),
    path("analytics/", views.analytics_page, name="analytics"),
    path("versions/", views.version_history, name="versions"),
    path("settings/", views.settings_page, name="settings"),
]
