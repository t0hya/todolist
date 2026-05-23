from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    プロジェクト独自ユーザ。
    将来の拡張余地を確保するために AbstractUser を継承して定義しておく。
    """

    class Meta(AbstractUser.Meta):
        verbose_name = "ユーザー"
        verbose_name_plural = "ユーザー"


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
        verbose_name="ユーザー",
    )
    display_name = models.CharField("表示名", max_length=50, blank=True)
    bio = models.TextField("自己紹介", blank=True)
    created_at = models.DateTimeField("作成日時", auto_now_add=True)
    updated_at = models.DateTimeField("更新日時", auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "プロフィール"
        verbose_name_plural = "プロフィール"

    def __str__(self) -> str:
        return self.display_name or self.user.username
