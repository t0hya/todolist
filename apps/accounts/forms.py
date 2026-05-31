from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import User


class SignupForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username",)


class PasskeyAuthenticationForm(AuthenticationForm):
    """パスワードログイン用フォーム。username 入力に WebAuthn の
    autofill / conditional UI を効かせるため autocomplete を拡張する。"""

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.fields["username"].widget.attrs["autocomplete"] = "username webauthn"
