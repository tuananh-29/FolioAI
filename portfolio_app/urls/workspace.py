from django.urls import path

from portfolio_app import views

urlpatterns = [
    path("editor/", views.editor_workspace, name="editor"),
    path("profile/", views.profile_view, name="profile"),

    path("projects/", views.project_list, name="project_list"),
    path("projects/new/", views.project_form, name="project_create"),
    path("projects/<int:pk>/edit/", views.project_form, name="project_edit"),
    path("projects/<int:pk>/delete/", views.project_delete, name="project_delete"),

    path("skills/", views.skill_list, name="skill_list"),
    path("skills/new/", views.skill_form, name="skill_create"),
    path("skills/<int:pk>/edit/", views.skill_form, name="skill_edit"),
    path("skills/<int:pk>/delete/", views.skill_delete, name="skill_delete"),

    path("certificates/", views.certificate_list, name="certificate_list"),
    path("certificates/new/", views.certificate_form, name="certificate_create"),
    path("certificates/<int:pk>/edit/", views.certificate_form, name="certificate_edit"),
    path("certificates/<int:pk>/delete/", views.certificate_delete, name="certificate_delete"),
]
