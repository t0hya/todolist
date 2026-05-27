from django.conf import settings
from django.contrib.auth import login
from django.shortcuts import resolve_url
from django.views.generic.edit import CreateView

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
