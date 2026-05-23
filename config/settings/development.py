"""ローカル開発用設定。"""

from .base import *

DEBUG = True

# 開発時はホスト名を縛らない
ALLOWED_HOSTS = ["*"]
