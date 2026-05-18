.PHONY: up down build logs ps test shell-app shell-db prod

up:
	docker compose up -d

down:
	docker compose down

build:
	docker compose build

logs:
	docker compose logs -f

ps:
	docker compose ps

test:
	docker compose exec api go test ./...

shell-app:
	docker compose exec api sh

shell-db:
	docker compose exec db psql -U $(DB_USER)

prod: build
	docker compose -f docker-compose.yml up -d
