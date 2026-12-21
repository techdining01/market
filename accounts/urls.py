from django.urls import path
from . import views


urlpatterns = [
    path(
        "register/",
        views.register,
        name="register",
    ),
    path(
        "login/",
        views.login_user,
        name="login",
    ),
    path(
        "activate/<uidb64>/<token>",
        views.activate,
        name="activate",
    ),
    path(
        "logout/",
        views.logout_user,
        name="logout",
    ),
    path(
        "dashboard/",
        views.dashboard,
        name="dashboard",
    ),
    path(
        "forget-password-form/",
        views.forget_password_form,
        name="forget_password_form",
    ),
    path(
        "password-reset_done/",
        views.password_reset_done,
        name="password_reset_done",
    ),
    path(
        "change-password-form/",
        views.change_password_form,
        name="change_password_form",
    ),
    path(
        "password-reset-validation/<uidb64>/<token>",
        views.password_reset_validation,
        name="password_reset_validation",
    ),
]
