from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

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
