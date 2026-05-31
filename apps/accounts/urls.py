from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from .forms import PasskeyAuthenticationForm
from .views import PasskeyView, SignupView

app_name = "accounts"

urlpatterns = [
    path(
        "login/",
        LoginView.as_view(
            template_name="accounts/login.html",
            authentication_form=PasskeyAuthenticationForm,
        ),
        name="login",
    ),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("signup/", SignupView.as_view(), name="signup"),
    path("passkey/", PasskeyView.as_view(), name="passkey"),
]
