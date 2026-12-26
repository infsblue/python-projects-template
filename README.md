# Project Name

Short description of the project.

## Getting Started

### Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) (recommended) or `pip`
- Docker & Docker Compose (for multi-service integration tests)
- `make` (optional, for shortcut commands)

### Quick Setup

```bash
# Copy .env, install dependencies with uv, and enable git pre-commit hooks
make setup
```

Or manually:

```bash
cp .env.example .env
uv sync --dev
uv run pre-commit install
```

## Common Commands (`Makefile`)

| Command | Description |
| :--- | :--- |
| `make setup` | Copy `.env.example`, sync dev dependencies, and install pre-commit hooks |
| `make lint` | Run Ruff linter, Ruff format check, and Mypy strict type checking |
| `make format` | Auto-fix lint issues and format code with Ruff |
| `make test` | Run fast host unit tests (`tests/unit`) with coverage report |
| `make test-int` | Build/start Compose stack, run `tests/integration`, and tear down |
| `make up` / `make down` | Start or stop the multi-service Docker Compose stack |

## Testing & Development

Tests are split into **host unit tests** (`tests/unit`) and **container integration tests** (`tests/integration`):

```bash
# 1. Lint, format check, and strict static type check on host
uv run ruff check .
uv run ruff format --check .
uv run mypy

# 2. Run isolated unit tests with coverage on host (no Docker needed)
uv run pytest tests/unit --cov=my_package --cov-report=term-missing

# 3. Run multi-service integration tests inside the container network
docker compose up -d --build --wait
docker compose exec -T api pytest tests/integration
docker compose down -v
```

## Project Structure

```text
.
├── .dockerignore
├── .editorconfig
├── .env.example
├── .github/
│   ├── dependabot.yml
│   ├── pull_request_template.md
│   └── workflows/
│       └── ci.yml
├── .gitignore
├── .pre-commit-config.yaml
├── AGENTS.md
├── Dockerfile
├── LICENSE
├── Makefile
├── README.md
├── docker-compose.yml
├── pyproject.toml
├── src/
│   └── my_package/
│       ├── __init__.py
│       ├── api.py
│       ├── config.py
│       ├── main.py
│       ├── py.typed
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

## License

MIT License — see [LICENSE](LICENSE) for details.
