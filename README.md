# Project Name

Short description of the project.

## Getting Started

### Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) (recommended) or `pip`
- Docker & Docker Compose (for multi-service integration tests)

### Setup

```bash
# Clone the repository and enter the directory
cp .env.example .env

# Install dependencies (using uv)
uv sync --dev

# Enable git pre-commit hooks (blocks direct commits to main + runs Ruff)
uv run pre-commit install
```

Alternatively, with standard `venv` and `pip`:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pre-commit install
```

## Usage

```bash
# Run CLI entrypoint locally
uv run python -m my_package.main

# Start the full multi-service container stack (API, Worker, Postgres, Redis, MinIO)
docker compose up -d --build --wait
```

## Testing & Development

Tests are split into **host unit tests** (`tests/unit`) and **container integration tests** (`tests/integration`):

```bash
# 1. Lint and check formatting on host
uv run ruff check .
uv run ruff format --check .

# 2. Run fast isolated unit tests on host (default pytest target; no Docker needed)
uv run pytest

# 3. Run multi-service integration tests inside the container network
docker compose up -d --build --wait
docker compose exec -T api pytest tests/integration
docker compose down -v

# Run all pre-commit hooks across the repo
uv run pre-commit run --all-files
```

## Project Structure

```text
.
├── .dockerignore
├── .env.example
├── .github/
│   └── workflows/
│       └── ci.yml
├── .gitignore
├── .pre-commit-config.yaml
├── Dockerfile
├── README.md
├── docker-compose.yml
├── pyproject.toml
├── src/
│   └── my_package/
│       ├── __init__.py
│       ├── api.py
│       ├── config.py
│       ├── main.py
│       ├── services.py
│       └── worker.py
└── tests/
    ├── integration/
    │   ├── __init__.py
    │   └── test_services_ping.py
    └── unit/
        ├── __init__.py
        └── test_main.py
```
