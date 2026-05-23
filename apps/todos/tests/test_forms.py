from django.test import SimpleTestCase

from apps.todos.forms import TodoForm


class TestTodoForm(SimpleTestCase):
    def test_title_is_required(self):
        form = TodoForm(data={"title": "", "description": "x", "is_done": False})

        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_valid_with_title_only(self):
        form = TodoForm(data={"title": "task", "description": "", "is_done": False})

        self.assertTrue(form.is_valid())
