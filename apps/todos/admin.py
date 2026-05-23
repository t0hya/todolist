from django.contrib import admin

from .models import Tag, Todo, TodoComment


@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "is_done", "created_at", "updated_at")
    list_filter = ("is_done", "created_at")
    search_fields = ("title", "description", "user__username")
    ordering = ("-created_at",)
    filter_horizontal = ("tags",)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name", "user", "created_at")
    search_fields = ("name", "user__username")
    ordering = ("name",)


@admin.register(TodoComment)
class TodoCommentAdmin(admin.ModelAdmin):
    list_display = ("todo", "user", "created_at", "updated_at")
    search_fields = ("body", "todo__title", "user__username")
    ordering = ("-created_at",)
