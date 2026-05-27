from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .factories import UserFactory

User = get_user_model()


class TestSignupView(TestCase):
    url = None

    @classmethod
    def setUpTestData(cls):
        cls.url = reverse("accounts:signup")

    def test_signup_creates_user_and_auto_logs_in(self):
        response = self.client.post(
            self.url,
            {
                "username": "newbie",
                "password1": "complex-passw0rd!",
                "password2": "complex-passw0rd!",
            },
        )

        self.assertRedirects(response, reverse("todos:list"))
        self.assertTrue(User.objects.filter(username="newbie").exists())
        self.assertIsNotNone(self.client.session.get("_auth_user_id"))

    def test_signup_invalid_password_mismatch(self):
        response = self.client.post(
            self.url,
            {
                "username": "newbie",
                "password1": "complex-passw0rd!",
                "password2": "different-passw0rd!",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="newbie").exists())


class TestLoginView(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory(username="alice")

    def test_login_with_valid_credentials_redirects_to_todos(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"username": "alice", "password": "testpass123"},
        )

        self.assertRedirects(response, reverse("todos:list"))

    def test_login_with_invalid_credentials_returns_form(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"username": "alice", "password": "wrong-password"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertIsNone(self.client.session.get("_auth_user_id"))


class TestLogoutView(TestCase):
    def test_logout_redirects_to_login(self):
        user = UserFactory()
        self.client.force_login(user)

        response = self.client.post(reverse("accounts:logout"))

        self.assertRedirects(response, reverse("accounts:login"))
        self.assertIsNone(self.client.session.get("_auth_user_id"))


class TestPasskeyView(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.url = reverse("accounts:passkey")
        cls.user = UserFactory(username="alice")

    def test_requires_login(self):
        response = self.client.get(self.url)

        self.assertRedirects(response, f"{reverse('accounts:login')}?next={self.url}")

    def test_renders_registration_widget_for_logged_in_user(self):
        self.client.force_login(self.user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        # ライブラリ JS が参照する固定 id とブートストラップ用 config が出力される
        self.assertContains(response, 'id="passkey-register-button"')
        self.assertContains(response, 'id="otp_webauthn_config"')
