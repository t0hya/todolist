from django.test import TestCase

from apps.todos.models import Todo

from .factories import TodoFactory


class TestTodoModel(TestCase):
    def test_str_returns_title(self):
        todo = TodoFactory(title="買い物に行く")

        self.assertEqual(str(todo), "買い物に行く")

    def test_meta_ordering_is_created_at_desc(self):
        older = TodoFactory()
        newer = TodoFactory()

        todos = list(Todo.objects.all())

        self.assertEqual(todos, [newer, older])
