.PHONY: help setup lint format test test-int up down

help: ## Show available make commands
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-14s %s\n", $$1, $$2}'

setup: ## Install dependencies with uv and enable git pre-commit hooks
	@[ -f .env ] || cp .env.example .env
	uv sync --dev
	uv run pre-commit install

lint: ## Run Ruff linter, formatter check, and Mypy static type checking
	uv run ruff check .
	uv run ruff format --check .
	uv run mypy

format: ## Auto-fix lint issues and format code with Ruff
	uv run ruff check --fix .
	uv run ruff format .

test: ## Run isolated host unit tests with coverage report
	uv run pytest tests/unit --cov=my_package --cov-report=term-missing

test-int: ## Start Docker Compose stack, run container integration tests, and tear down
	docker compose up -d --build --wait
	@status=0; docker compose exec -T api pytest tests/integration || status=$$?; docker compose down -v; exit $$status

up: ## Start the full multi-service Docker Compose stack in the background
	docker compose up -d --build --wait

down: ## Stop and remove Docker Compose containers and volumes
	docker compose down -v
