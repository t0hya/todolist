# tasklite

Django 学習用に作っている、ごくシンプルな TODO アプリのサンドボックスです。
本番デプロイは想定していませんが、「いつでもデプロイできる構成」を意識して作っています。

## 技術スタック

- Python 3.12 / Django 5.x
- PostgreSQL 16
- HTML / CSS / jQuery（CSS フレームワーク・SPA フレームワークは未使用）
- Docker / docker-compose（`web` と `db` の 2 コンテナ）

## 機能

- ユーザー認証（サインアップ / ログイン / ログアウト）
- TODO の CRUD（自分の TODO のみ操作可能）
- 完了状態の切り替え（jQuery + Ajax）

## 必要なもの

- Docker Desktop（または Docker Engine + Docker Compose v2）

ホスト側に Python / PostgreSQL を直接入れる必要はありません。

## セットアップ

```bash
# 1. リポジトリを取得
git clone <このリポジトリの URL>
cd tasklite

# 2. 環境変数ファイルを用意
cp .env.example .env

# 3. コンテナをビルド & 起動
docker compose up -d --build

# 4. マイグレーション
docker compose exec web python manage.py migrate

# 5. (任意) 管理ユーザーを作成
docker compose exec web python manage.py createsuperuser
```

ブラウザで http://localhost:8000/ を開くとログイン画面に遷移します。

## よく使うコマンド

```bash
# 起動 / 停止
docker compose up -d
docker compose down

# ログ確認
docker compose logs -f web

# Django shell
docker compose exec web python manage.py shell

# テスト実行
docker compose exec web python manage.py test

# Lint / フォーマット
docker compose exec web ruff check .
docker compose exec web ruff format .

# 型チェック
docker compose exec web mypy apps config

# DB に直接入る
docker compose exec db psql -U django -d tasklite
```

## ディレクトリ構成

```
tasklite/
├── config/           # Django プロジェクト設定 (settings は base/development/production に分割)
├── apps/
│   ├── accounts/     # ユーザー認証
│   └── todos/        # TODO 機能
├── templates/        # プロジェクト共通テンプレート
├── static/           # CSS / JS / 画像
├── docs/             # フェーズ別 TODO などのドキュメント
├── compose.yaml
├── Dockerfile
└── manage.py
```

## ライセンス

学習用のため特に定めていません。自由に参考にしてください。
