#!/usr/bin/env python3
"""devbox - Scaffold production-grade Docker dev environments.
Usage: devbox init <stack> <project-name> [--dir <path>]
       devbox list
"""
import json, os, shutil, sys, argparse
from pathlib import Path

REPO_URL = "https://github.com/tvsee555-jpg/devbox"
TEMPLATES_URL = f"{REPO_URL}/archive/refs/heads/main.zip"
TEMPLATE_DIR = Path(__file__).parent / "templates"

STACKS = {
    "python": {"port": 8000, "dir": "python-fastapi", "desc": "FastAPI + PostgreSQL 16 + Redis 7 + Nginx + Mailpit"},
    "node": {"port": 3000, "dir": "node-express", "desc": "Express + PostgreSQL 16 + Redis 7 + Nginx + Mailpit"},
    "go": {"port": 8080, "dir": "go-server", "desc": "Go (chi) + PostgreSQL 16 + Redis 7 + Nginx + Mailpit"},
    "rust": {"port": 8080, "dir": "rust-server", "desc": "Rust (Axum) + PostgreSQL 16 + Redis 7 + Nginx + Mailpit"},
    "nextjs": {"port": 3000, "dir": "nextjs-fullstack", "desc": "Next.js + PostgreSQL 16 + Redis 7 + Nginx + Mailpit"},
}


def cmd_list():
    print(f"devbox - Production-grade Docker dev environments")
    print()
    print("Usage: devbox init <stack> <project-name>")
    print()
    print("Stacks:")
    for name, info in STACKS.items():
        print(f"  {name:8} :{info['port']}  {info['desc']}")
    print()
    print("Quick start:")
    print("  devbox init node my-api")
    print("  cd my-api && docker compose up -d")


def cmd_init(stack, project_name, output_dir):
    info = STACKS.get(stack)
    if not info:
        print(f"Unknown stack: {stack}")
        print("Available: " + ", ".join(STACKS.keys()))
        sys.exit(1)

    src = TEMPLATE_DIR / info["dir"]
    if not src.exists():
        print(f"Templates not found. Clone from {REPO_URL}")
        print(f"  git clone {REPO_URL}.git")
        sys.exit(1)

    dest = Path(output_dir or ".") / project_name
    if dest.exists():
        print(f"Directory already exists: {dest}")
        sys.exit(1)

    shutil.copytree(src, dest)
    print(f"✓ Scaffolded {project_name}/ from {stack} template")
    print()
    print("Quick start:")
    print(f"  cd {project_name}")
    print(f"  cp .env.example .env")
    print(f"  docker compose up -d")
    print(f"  open http://localhost:{info['port']}")
    print()
    print("Makefile commands:")
    print(f"  make up       Start all services")
    print(f"  make down     Stop all services")
    print(f"  make logs     Follow logs")
    print(f"  make test     Run tests")
    print(f"  make prod     Production build")


def main():
    parser = argparse.ArgumentParser(description="devbox - Docker dev environment scaffolder")
    sub = parser.add_subparsers(dest="command")

    init_p = sub.add_parser("init", help="Scaffold a new project")
    init_p.add_argument("stack", help="Stack: " + ", ".join(STACKS.keys()))
    init_p.add_argument("project", help="Project name")
    init_p.add_argument("--dir", help="Output directory")

    sub.add_parser("list", help="List available stacks")
    sub.add_parser("help", help="Show help")

    args = parser.parse_args()
    if args.command == "init":
        cmd_init(args.stack, args.project, args.dir)
    else:
        cmd_list()


if __name__ == "__main__":
    main()
