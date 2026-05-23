from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import QuerySet
from django.http import HttpRequest, JsonResponse
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views import View
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import TodoForm
from .models import Todo


class _OwnedTodoQuerysetMixin(LoginRequiredMixin, View):
    """ログインユーザー自身の TODO だけに絞り込む。"""

    def get_queryset(self) -> QuerySet[Todo]:
        # LoginRequiredMixin により request.user は必ず認証済み User。
        # mypy は User | AnonymousUser 型として推論するため misc を抑制。
        return Todo.objects.filter(user=self.request.user)  # type: ignore[misc]


class TodoListView(_OwnedTodoQuerysetMixin, ListView):
    model = Todo
    template_name = "todos/todo_list.html"
    context_object_name = "todos"


class TodoCreateView(LoginRequiredMixin, CreateView):
    model = Todo
    form_class = TodoForm
    template_name = "todos/todo_form.html"
    success_url = reverse_lazy("todos:list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class TodoUpdateView(_OwnedTodoQuerysetMixin, UpdateView):
    model = Todo
    form_class = TodoForm
    template_name = "todos/todo_form.html"
    success_url = reverse_lazy("todos:list")


class TodoDeleteView(_OwnedTodoQuerysetMixin, DeleteView):
    model = Todo
    template_name = "todos/todo_confirm_delete.html"
    success_url = reverse_lazy("todos:list")


@login_required
@require_POST
def toggle_done(request: HttpRequest, pk: int) -> JsonResponse:
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    todo.is_done = not todo.is_done
    todo.save(update_fields=["is_done", "updated_at"])
    return JsonResponse({"is_done": todo.is_done})
