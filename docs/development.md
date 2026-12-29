# Work on Folio

[← Overview](../README.md) · [Host it yourself](self-hosting.md)

[Run it with hot reload](#run-it-with-hot-reload) · [Tests](#tests) · [Where things are](#where-things-are) · [Change the database](#change-the-database) · [Change the README graphics](#change-the-readme-graphics)

You need Node 22 and a stack that runs; see [Install](self-hosting.md#install).

## Run it with hot reload

The Vite dev server sends `/api` to `localhost:3000`, but the stack keeps that port closed. Open it on your own machine with a file `docker-compose.override.yml`:

```yaml
services:
  api:
    ports:
      - "127.0.0.1:3000:3000"
```

```bash
docker compose up -d
```

```bash
cd web && npm ci && npm run dev
```

Sign in at <http://localhost:8080> first. Then open <http://localhost:5173>: the browser uses the same session for both.

After a change in `api/`, rebuild that container:

```bash
docker compose up -d --build api
```

## Tests

```bash
cd api && npm ci && npm test
```

```bash
cd web && npm ci && npx vitest run
```

The tests need no database and no Redis.

## Where things are

```text
api/                     Fastify and Drizzle
├─ src/routes/           one file for each part of the REST API
├─ src/services/         notes, folders, tags, search
├─ src/auth/             Google sign-in and sessions
├─ src/db/schema.ts      the tables
└─ drizzle/              SQL migrations, applied when the api starts
web/                     React and Vite
├─ src/screens/          one file for each page
├─ src/components/       sidebar, cards, dialogs
├─ src/editor/           the BlockNote editor and its style
├─ src/theme/            colours and fonts
└─ nginx.conf.template   serves the app and passes /api on
scripts/backup.sh        writes a backup of the database
design/                  the first design of the screens
```

## Change the database

Edit `api/src/db/schema.ts`, then create the migration:

```bash
cd api && npm run db:generate
```

The search index is kept up to date by a trigger written by hand in `api/drizzle/`. `db:generate` does not know about it.

## Change the README graphics

Edit [`assets/generate.py`](../assets/generate.py), then:

```bash
python3 assets/generate.py
```
