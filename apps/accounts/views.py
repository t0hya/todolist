from typing import Any

from django.conf import settings
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import resolve_url
from django.views.generic import TemplateView
from django.views.generic.edit import CreateView
from django_otp_webauthn.helpers import get_credential_model

from .forms import SignupForm


class SignupView(CreateView):
    form_class = SignupForm
    template_name = "accounts/signup.html"

    def get_success_url(self) -> str:
        return resolve_url(settings.LOGIN_REDIRECT_URL)

    def form_valid(self, form):
        response = super().form_valid(form)
        # 複数の認証バックエンドを設定しているため、明示的にパスワード認証側を指定する
        # （WebAuthn バックエンド併設後は backend 引数が必須になる）。
        login(
            self.request,
            self.object,
            backend="django.contrib.auth.backends.ModelBackend",
        )
        return response


class PasskeyView(LoginRequiredMixin, TemplateView):
    """ログイン済みユーザーが自分の Passkey を登録・確認する画面。

    WebAuthn ceremony 本体（challenge 取得・navigator.credentials.create・
    サーバー送信）は render_otp_webauthn_register_scripts が読み込む
    ライブラリ同梱 JS が担当する。ここでは画面とコンテキストのみ用意する。
    """

    template_name = "accounts/passkey.html"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["credentials"] = get_credential_model().objects.filter(
            user=self.request.user
        )
        return context
