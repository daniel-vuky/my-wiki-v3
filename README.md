<a name="top"></a>

<div align="center">

<img src="assets/header.svg" alt="Folio: a writing-first wiki you host yourself" width="100%" />

<a href="docs/self-hosting.md"><img src="https://img.shields.io/badge/Docker_Compose-self--hosted-c98a2b?style=for-the-badge" alt="Self-hosted with Docker Compose" /></a>
<a href="web/package.json"><img src="https://img.shields.io/badge/React-19-c9636f?style=for-the-badge" alt="React 19" /></a>
<a href="api/package.json"><img src="https://img.shields.io/badge/Fastify-5-4484c4?style=for-the-badge" alt="Fastify 5" /></a>
<a href="docker-compose.yml"><img src="https://img.shields.io/badge/PostgreSQL-16-2f9483?style=for-the-badge" alt="PostgreSQL 16" /></a>

**A quiet place for your notes, on your own server: write in blocks, sort into folders, find it again in a moment.**

**Guides:** [Host it yourself](docs/self-hosting.md) · [Development](docs/development.md)

</div>

<br />

<div align="center">
  <a href="#-write"><img src="assets/card-write.svg" width="32%" alt="Write: a block editor that saves while you write" /></a>
  <a href="#-organise"><img src="assets/card-organise.svg" width="32%" alt="Organise: folders inside folders, tags and favourites" /></a>
  <a href="#-find"><img src="assets/card-find.svg" width="32%" alt="Find: full-text search from the start of a word" /></a>
</div>

<br />

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/editor-dark.png" />
  <img src="assets/editor-light.png" width="100%" alt="A note open in Folio, with favourites and tags in the sidebar" />
</picture>
</p>

<img src="assets/divider.svg" width="100%" alt="" />

## 🚀 Get started

<img src="assets/flow-start.svg" width="100%" alt="Clone → Google client → Settings → Start → Write" />

```bash
git clone https://github.com/daniel-vuky/my-wiki-v3.git folio && cd folio
```

```bash
cp .env.example .env
```

Fill in `.env`; **[the guide](docs/self-hosting.md#install)** shows how to get the Google client. Then:

```bash
docker compose up -d --build
```

Folio is now at <http://localhost:8080>.

<img src="assets/divider.svg" width="100%" alt="" />

## 📝 Write

Type `/` for headings, lists, checklists, tables, code and images from a link. There is no save button: Folio saves when you pause. Pick a dark or light theme, one of four accent colours, and a serif or sans font for the editor. Your choice follows your account.

## 📁 Organise

Folders have a colour and a description, and can hold other folders. Tags connect notes across folders. Star a note or a folder to keep it in the sidebar.

## 🔎 Find

Results appear as you type, from the start of a word: `dist` finds *distributed*. Titles count more than tags, and tags more than text. Matches are highlighted, and you can narrow them down to one folder.

Search is made for English. Words with accents, as in Vietnamese, are often not found.

<img src="assets/divider.svg" width="100%" alt="" />

## 🧱 What runs on your server

<img src="assets/stack.svg" width="100%" alt="Browser or proxy → web on WEB_PORT → api → PostgreSQL and Redis, on a private Docker network" />

| Container | Built with | Does |
|---|---|---|
| **web** | React, BlockNote, nginx | Serves the app and passes `/api` on |
| **api** | Fastify, Drizzle | Signs people in, and stores and searches notes |
| **db** | PostgreSQL | Keeps notes, folders, tags and accounts |
| **redis** | Redis | Keeps sessions, a short cache and request limits |

## 🔒 Safety

- **Choose who gets in.** Set `ALLOWED_EMAILS`. While it is empty, anyone with a Google account can sign in.
- **Notes are private.** Each account sees only its own. The Share button does nothing yet.
- **One open port.** Put a proxy or tunnel with HTTPS in front of it before you open it to the internet.
- **Make backups.** [One command](docs/self-hosting.md#back-up) writes the database to a file. Nothing runs it for you.
- **Google is involved.** It handles the sign-in, and the app loads its fonts from Google Fonts.

<img src="assets/divider.svg" width="100%" alt="" />

## 🤝 Support

Report bugs and ideas in [Issues](https://github.com/daniel-vuky/my-wiki-v3/issues). Issues are public, so leave out secrets and private notes. To change the code, start with the [development guide](docs/development.md).

This repository has no licence yet, so all rights are reserved.

<div align="center">

[⬆ Back to top](#top)

</div>
