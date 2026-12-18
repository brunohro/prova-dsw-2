from django.urls import path
from .views import SignupView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth import views as auth_views

app_name = "contas"

urlpatterns = [
    path("login/", auth_views.LoginView.as_view(template_name="contas/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("signup/", SignupView.as_view(), name="signup"), 
]
