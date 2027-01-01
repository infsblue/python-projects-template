# Project Name

Standard Python 3.15+ repository template with `uv`, strict typing, host vs. container test separation, multi-service Docker Compose stack, and automated GitHub Actions CI.

## Using This Template

1. Click **Use this template → Create a new repository** on GitHub.
2. Rename `src/my_package` and update `name = "my-package"` (and `[tool.hatch.build.targets.wheel]` / `--cov=my_package`) in `pyproject.toml`, `Makefile`, `Dockerfile`, `docker-compose.yml`, and `.github/workflows/ci.yml`.
3. Run `make setup` locally to initialize `.env`, install dependencies, and activate Git pre-commit hooks.

## Getting Started

### Prerequisites

- Python 3.15+
- [uv](https://docs.astral.sh/uv/) (recommended) or `pip`
- Docker & Docker Compose (for multi-service integration tests)
- `make` (optional, for shortcut commands)

### Quick Setup

```bash
# Copy .env.example -> .env, sync dev dependencies with uv, and install pre-commit hooks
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
| `make help` | List all available `Makefile` targets |
| `make setup` | Copy `.env.example`, sync dev dependencies, and install pre-commit hooks |
| `make lint` | Run Ruff linter, Ruff format check, and Mypy strict type checking |
| `make format` | Auto-fix lint issues and format code with Ruff |
| `make test` | Run fast host unit tests (`tests/unit`) with line & branch coverage |
| `make test-int` | Build/start Compose stack, run `tests/integration`, and tear down |
| `make up` / `make down` | Start or stop the multi-service Docker Compose stack |

## Container Stack (`docker-compose.yml`)

| Service | Image / Build | Port(s) | Purpose & Healthcheck |
| :--- | :--- | :--- | :--- |
| `api` | Local `Dockerfile` (FastAPI) | `8000` | HTTP API (`/health`, `/ping`) |
| `worker` | Local `Dockerfile` (Python) | — | Background worker publishing Redis heartbeat (`worker:heartbeat`) |
| `postgres` | `postgres:16-alpine` | `5432` | Relational database (`pg_isready`) |
| `redis` | `redis:7-alpine` | `6379` | Cache, broker, and worker heartbeat store (`redis-cli ping`) |
| `minio` | `cgr.dev/chainguard/minio:latest` | `9000`, `9001` | S3-compatible object storage (API `:9000`, Console `:9001`) |

## Quality, CI & Repository Guardrails

- **Host vs. Container Test Split**:
  - `tests/unit/` (`@pytest.mark.unit`): Default `pytest` target; runs in milliseconds on the host with zero Docker dependencies and reports coverage via `pytest-cov`.
  - `tests/integration/` (`@pytest.mark.integration`): Runs inside the `api` container (`docker compose exec -T api pytest tests/integration`) with round-trip `ping_*` checks across all 5 services.
- **Linting & Strict Typing**: Ruff (`E`, `F`, `I`, `UP`, `B`, `SIM`, target `py315`) + Mypy (`strict = true`, `python_version = "3.15"`) + PEP 561 `src/my_package/py.typed` marker.
- **Git Pre-commit Hooks (`.pre-commit-config.yaml`)**: Blocks accidental local commits directly to `main` (`no-commit-to-branch`), checks YAML/TOML/whitespace, and runs Ruff check + format on staged files.
- **GitHub Actions CI (`.github/workflows/ci.yml`)**:
  - Runs on Pull Requests targeting `main` with `concurrency` auto-cancellation for superseded pushes.
  - **Job 1 — Unit Tests & Lint (Host)**: Ruff, Mypy strict, and `pytest tests/unit` with coverage on Python 3.15.
  - **Job 2 — Integration Tests (Containers)**: Runs only after Job 1 passes; boots the 5-service Compose stack with `--wait`, runs `pytest tests/integration`, dumps logs on failure, and tears down cleanly.
- **Automated Maintenance & Conventions**:
  - `.github/dependabot.yml`: Weekly grouped update PRs for Python packages (`pyproject.toml`), GitHub Actions, and `Dockerfile`.
  - `.github/pull_request_template.md`: Standard Summary / Changes / Test Plan checklist on new PRs.
  - `.editorconfig` & `AGENTS.md`: Consistent IDE formatting and repository conventions for AI coding assistants.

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
