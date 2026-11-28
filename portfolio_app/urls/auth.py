from django.urls import path

from portfolio_app import views

urlpatterns = [
    path("accounts/login/", views.FolioLoginView.as_view(), name="login"),
    path("accounts/logout/", views.FolioLogoutView.as_view(), name="logout"),
    path("accounts/register/", views.register_view, name="register"),
]
