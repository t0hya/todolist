"""本番想定の設定雛形（実デプロイは未実施）。"""

from .base import *
from .base import env

DEBUG = False

# 必ず DJANGO_ALLOWED_HOSTS を環境変数で渡す
ALLOWED_HOSTS = env.list("DJANGO_ALLOWED_HOSTS")

# クッキー類は HTTPS 前提
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

# Passkey / WebAuthn は HTTPS 必須（localhost のみ例外）。本番では:
#   - OTP_WEBAUTHN_RP_ID は本番ドメイン（例: "example.com"）
#   - OTP_WEBAUTHN_ALLOWED_ORIGINS は https:// 始まり（例: "https://example.com"）
#   - 各 Origin は RP_ID 自身か、そのサブドメインでなければならない
# 値は base.py が環境変数から読むため、ここでは方針コメントのみ（実装は不要）。
