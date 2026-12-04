from django.contrib.auth import views as auth_views
from django.urls import path
from rest_framework.authtoken.views import ObtainAuthToken
from . import views, api_views

urlpatterns = [
    # Web pages
    path("login/", auth_views.LoginView.as_view(), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),  # POST only in Django 5
    path("signup/", views.SignUpView.as_view(), name="signup"),
    # API
    path("api/auth/register/", api_views.RegisterView.as_view(), name="api-register"),
    path("api/auth/login/", ObtainAuthToken.as_view(), name="api-login"),
    path("api/auth/logout/", api_views.LogoutView.as_view(), name="api-logout"),
]