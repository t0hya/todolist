from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django_otp_webauthn.admin import WebAuthnCredentialAdmin
from django_otp_webauthn.helpers import get_credential_model

from .models import Profile, User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    """AbstractUser の標準フィールド構成をそのまま使う。"""

    pass


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "display_name", "created_at", "updated_at")
    search_fields = ("user__username", "display_name")
    ordering = ("-created_at",)


# django-otp-webauthn は admin クラスを提供するが自動登録しないため、ここで登録する。
admin.site.register(get_credential_model(), WebAuthnCredentialAdmin)
