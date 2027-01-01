# Agent Guidelines

Conventions for AI coding assistants working in repositories created from this template:

1. **Branching & Commits**: Never commit or push directly to `main` (`pre-commit` enforces `no-commit-to-branch`). Always create a feature branch and open a Pull Request.
2. **Environment & Tooling**: Manage Python 3.15+ environments and dependencies with `uv` (`uv sync --dev`, `uv run ...`) or the root `Makefile`.
3. **Code Quality & Typing**:
   - All functions and methods in `src/` and `tests/` must carry full Python 3.15+ type annotations (`mypy` runs in `strict = true` mode).
   - Format and lint with Ruff (`make format` / `make lint`) keeping lines `<= 100` chars.
4. **Test Separation**:
   - `tests/unit/` (`@pytest.mark.unit`): Fast, isolated unit tests running on the host (`make test`). Never require live network or container services here—mock or use in-memory clients.
   - `tests/integration/` (`@pytest.mark.integration`): Multi-service tests running inside the Compose network (`make test-int` / `docker compose exec -T api pytest tests/integration`).
5. **CI Workflows**: GitHub Actions workflows live in `.github/workflows/ci.yml` (`unit` job on host + `integration` job on Docker Compose).
