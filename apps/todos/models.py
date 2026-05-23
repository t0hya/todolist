from django.conf import settings
from django.db import models


class Tag(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tags",
        verbose_name="ユーザー",
    )
    name = models.CharField("名前", max_length=50)
    created_at = models.DateTimeField("作成日時", auto_now_add=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "タグ"
        verbose_name_plural = "タグ"
        constraints = [
            models.UniqueConstraint(fields=["user", "name"], name="tag_user_name_unique"),
        ]

    def __str__(self) -> str:
        return self.name


class Todo(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="todos",
        verbose_name="ユーザー",
    )
    title = models.CharField("タイトル", max_length=200)
    description = models.TextField("詳細", blank=True)
    is_done = models.BooleanField("完了", default=False)
    tags = models.ManyToManyField(
        Tag,
        blank=True,
        related_name="todos",
        verbose_name="タグ",
    )
    created_at = models.DateTimeField("作成日時", auto_now_add=True)
    updated_at = models.DateTimeField("更新日時", auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "TODO"
        verbose_name_plural = "TODO"
        indexes = [
            models.Index(fields=["user", "created_at"], name="todo_user_created_idx"),
        ]

    def __str__(self) -> str:
        return self.title


class TodoComment(models.Model):
    todo = models.ForeignKey(
        Todo,
        on_delete=models.CASCADE,
        related_name="comments",
        verbose_name="TODO",
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="todo_comments",
        verbose_name="ユーザー",
    )
    body = models.TextField("本文")
    created_at = models.DateTimeField("作成日時", auto_now_add=True)
    updated_at = models.DateTimeField("更新日時", auto_now=True)

    class Meta:
        ordering = ["created_at"]
        verbose_name = "コメント"
        verbose_name_plural = "コメント"

    def __str__(self) -> str:
        return f"{self.todo.title}: {self.body[:20]}"
