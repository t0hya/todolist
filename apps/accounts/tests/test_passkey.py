"""Passkey（WebAuthn）のプロジェクト固有の配線を検証する。

ライブラリ本体の WebAuthn ロジック（ceremony・署名検証）は upstream で
テスト済みのため踏み込まない。URL 解決 / アクセス制御 / ログイン画面の
配線・設定のみを担保する。
"""

from django.conf import settings
from django.test import SimpleTestCase, TestCase
from django.urls import reverse


class TestWebAuthnUrlWiring(TestCase):
    def test_webauthn_urls_reverse(self):
        for name in (
            "credential-registration-begin",
            "credential-registration-complete",
            "credential-authentication-begin",
            "credential-authentication-complete",
        ):
            with self.subTest(name=name):
                self.assertTrue(reverse(f"otp_webauthn:{name}"))

    def test_registration_begin_requires_login(self):
        response = self.client.post(reverse("otp_webauthn:credential-registration-begin"))

        # 登録 begin はログイン必須。未ログインは 403 を返す
        self.assertEqual(response.status_code, 403)


class TestLoginPagePasskeyUI(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.url = reverse("accounts:login")

    def test_renders_passkey_verification_widget(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        # ライブラリ JS が参照する固定 id とブートストラップ用 config が出力される
        self.assertContains(response, 'id="passkey-verification-button"')
        self.assertContains(response, 'id="otp_webauthn_config"')

    def test_username_field_has_webauthn_autocomplete(self):
        response = self.client.get(self.url)

        # autofill / conditional UI 用に username 入力へ webauthn を付与している
        self.assertContains(response, 'autocomplete="username webauthn"')


class TestAuthenticationBackends(SimpleTestCase):
    def test_webauthn_backend_is_configured(self):
        # passwordless login には WebAuthnBackend が必須
        self.assertIn(
            "django_otp_webauthn.backends.WebAuthnBackend",
            settings.AUTHENTICATION_BACKENDS,
        )
