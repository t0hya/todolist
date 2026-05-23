import json

from django.test import TestCase
from django.urls import reverse

from apps.accounts.tests.factories import UserFactory
from apps.todos.models import Todo

from .factories import TodoFactory


class TestTodoListView(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.other = UserFactory()
        cls.mine = TodoFactory(user=cls.user, title="自分のタスク")
        TodoFactory(user=cls.other, title="他人のタスク")

    def test_requires_login(self):
        url = reverse("todos:list")

        response = self.client.get(url)

        self.assertRedirects(response, f"{reverse('accounts:login')}?next={url}")

    def test_shows_only_own_todos(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse("todos:list"))

        self.assertEqual(list(response.context["todos"]), [self.mine])


class TestTodoCrud(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()

    def setUp(self):
        self.client.force_login(self.user)

    def test_create_todo_attaches_current_user(self):
        response = self.client.post(
            reverse("todos:create"),
            {"title": "新しい TODO", "description": "詳細", "is_done": False},
        )

        self.assertRedirects(response, reverse("todos:list"))
        todo = Todo.objects.get(title="新しい TODO")
        self.assertEqual(todo.user, self.user)

    def test_update_own_todo(self):
        todo = TodoFactory(user=self.user, title="before")

        response = self.client.post(
            reverse("todos:update", args=[todo.pk]),
            {"title": "after", "description": "", "is_done": False},
        )

        self.assertRedirects(response, reverse("todos:list"))
        todo.refresh_from_db()
        self.assertEqual(todo.title, "after")

    def test_delete_own_todo(self):
        todo = TodoFactory(user=self.user)

        response = self.client.post(reverse("todos:delete", args=[todo.pk]))

        self.assertRedirects(response, reverse("todos:list"))
        self.assertFalse(Todo.objects.filter(pk=todo.pk).exists())


class TestTodoAccessControl(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.me = UserFactory()
        cls.other = UserFactory()
        cls.others_todo = TodoFactory(user=cls.other, is_done=False)

    def setUp(self):
        self.client.force_login(self.me)

    def test_update_others_todo_returns_404(self):
        response = self.client.get(reverse("todos:update", args=[self.others_todo.pk]))

        self.assertEqual(response.status_code, 404)

    def test_delete_others_todo_returns_404(self):
        response = self.client.post(reverse("todos:delete", args=[self.others_todo.pk]))

        self.assertEqual(response.status_code, 404)

    def test_toggle_others_todo_returns_404(self):
        response = self.client.post(reverse("todos:toggle", args=[self.others_todo.pk]))

        self.assertEqual(response.status_code, 404)
        self.others_todo.refresh_from_db()
        self.assertFalse(self.others_todo.is_done)


class TestTodoToggleView(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()

    def test_toggle_own_todo_flips_is_done_and_returns_json(self):
        todo = TodoFactory(user=self.user, is_done=False)
        self.client.force_login(self.user)

        response = self.client.post(reverse("todos:toggle", args=[todo.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response["Content-Type"].startswith("application/json"))
        self.assertEqual(json.loads(response.content), {"is_done": True})
        todo.refresh_from_db()
        self.assertTrue(todo.is_done)

    def test_toggle_requires_post(self):
        todo = TodoFactory(user=self.user)
        self.client.force_login(self.user)

        response = self.client.get(reverse("todos:toggle", args=[todo.pk]))

        self.assertEqual(response.status_code, 405)

    def test_toggle_requires_login(self):
        todo = TodoFactory()

        response = self.client.post(reverse("todos:toggle", args=[todo.pk]))

        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.url.startswith(reverse("accounts:login")))
