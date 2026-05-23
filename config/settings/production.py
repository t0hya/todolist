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
