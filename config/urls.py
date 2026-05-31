from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("apps.accounts.urls")),
    path("todos/", include("apps.todos.urls")),
    # Passkey / WebAuthn（begin/complete エンドポイント）
    path("webauthn/", include("django_otp_webauthn.urls", namespace="otp_webauthn")),
]
