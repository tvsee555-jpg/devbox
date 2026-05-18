# devbox

Scaffold production-grade Docker dev environments in seconds.

```bash
npx devbox init node my-api
cd my-api && docker compose up -d
# → http://localhost:3000
```

## Stacks

| Stack | Command | Port | Includes |
|---|---|---|---|
| Python/FastAPI | `devbox init python my-api` | :8000 | FastAPI, PostgreSQL 16, Redis 7, Nginx, Mailpit |
| Node/Express | `devbox init node my-api` | :3000 | Express, PostgreSQL 16, Redis 7, Nginx, Mailpit |
| Go | `devbox init go my-api` | :8080 | chi, PostgreSQL 16, Redis 7, Nginx, Mailpit |
| Rust | `devbox init rust my-api` | :8080 | Axum, PostgreSQL 16, Redis 7, Nginx, Mailpit |
| Next.js | `devbox init nextjs my-app` | :3000 | Next.js, PostgreSQL 16, Redis 7, Nginx, Mailpit |

Every stack includes PostgreSQL 16 with health checks, Redis 7, Nginx reverse proxy, and Mailpit for email testing.

## Install

```bash
# Via pip
pip install devbox-cli

# Via npm
npx devbox init python my-project

# Or just clone and use the Python script
git clone https://github.com/tvsee555-jpg/devbox.git
cd devbox
python devbox.py init python my-project
```

## License

MIT
