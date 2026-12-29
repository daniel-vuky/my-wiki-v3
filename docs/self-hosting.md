# Host Folio yourself

[← Overview](../README.md) · [Development](development.md)

[Install](#install) · [Settings](#settings) · [Your own domain](#your-own-domain) · [Back up](#back-up) · [Restore](#restore) · [Update](#update)

## Install

You need Docker with Compose v2, and a Google account to create the sign-in client.

**1. Get the code.**

```bash
git clone https://github.com/daniel-vuky/my-wiki-v3.git folio && cd folio
```

```bash
cp .env.example .env
```

**2. Create a Google client.** In the [Google Cloud Console](https://console.cloud.google.com/apis/credentials), create an OAuth client ID of the type *Web application*. Add this authorised redirect URI:

```text
http://localhost:8080/api/auth/google/callback
```

With your own domain, it is `https://your-domain/api/auth/google/callback`. The part before `/api` must equal `PUBLIC_BASE_URL`.

**3. Fill in `.env`.** Set `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` and `ALLOWED_EMAILS`. Replace every `change-me`: the database password appears twice, in `POSTGRES_PASSWORD` and in `DATABASE_URL`. This makes a good `SESSION_SECRET`:

```bash
openssl rand -hex 32
```

**4. Start it.** The database tables are created on the first start.

```bash
docker compose up -d --build
```

Open <http://localhost:8080> and sign in. A new account starts empty.

> [!WARNING]
> While `ALLOWED_EMAILS` is empty, anyone with a Google account can sign in and create notes on your server.

## Settings

All settings are in `.env`. Run `docker compose up -d` after a change.

| Variable | What it is |
|---|---|
| `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` | The database account. It is created on the first start; a later change here does not change it. |
| `DATABASE_URL` | `postgres://<user>:<password>@db:5432/<database>`, with the same values |
| `REDIS_URL` | `redis://redis:6379` |
| `WEB_PORT` | The port on your machine, `8080` by default |
| `API_PORT` | The port between the containers, `3000` by default. It is not open to the outside. |
| `SESSION_SECRET` | A long random text |
| `PUBLIC_BASE_URL` | The address people open, without a slash at the end |
| `ALLOWED_EMAILS` | Who may sign in, separated by commas. Empty means everyone. |
| `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | From the Google Cloud Console |

The api does not start while a required value is missing. `docker compose logs api` says which one.

## Your own domain

1. Point your reverse proxy or Cloudflare tunnel at `http://localhost:<WEB_PORT>`.
2. Set `PUBLIC_BASE_URL` to the `https://` address. The session cookie is then sent over HTTPS only.
3. Add the new redirect URI to the Google client.
4. Run `docker compose up -d`.

Folio has no HTTPS of its own, so leave that to the proxy.

## Back up

```bash
./scripts/backup.sh
```

This writes `backups/folio-<time>.sql.gz` and keeps the newest 14. Copy them to another machine too.

If you changed `POSTGRES_USER` or `POSTGRES_DB`, load your settings first:

```bash
set -a; . ./.env; set +a
```

The backup holds the database: notes, folders, tags, accounts and preferences. Files sent to `/api/uploads` are in the Docker volume `uploads` and are **not** part of it. The editor does not use that endpoint yet.

## Restore

> [!CAUTION]
> This deletes the current database. Make a backup of it first.

```bash
docker compose stop api
```

```bash
docker compose exec db sh -c 'dropdb -U "$POSTGRES_USER" "$POSTGRES_DB" && createdb -U "$POSTGRES_USER" "$POSTGRES_DB"'
```

```bash
gunzip -c backups/<file>.sql.gz | docker compose exec -T db sh -c 'psql -q -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
```

```bash
docker compose start api
```

## Update

Make a backup, then:

```bash
git pull && docker compose up -d --build
```

Changes to the database are applied when the api starts.
