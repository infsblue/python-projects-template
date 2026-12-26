# Project Name

Short description of the project.

## Getting Started

### Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) (recommended) or `pip`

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
uv run python -m my_package.main
```

## Development

```bash
# Lint and check formatting
uv run ruff check .
uv run ruff format --check .

# Run tests
uv run pytest

# Run all pre-commit hooks across the repo
uv run pre-commit run --all-files
```

## Project Structure

```text
.
├── .env.example
├── .github/
│   └── workflows/
│       └── ci.yml
├── .gitignore
├── .pre-commit-config.yaml
├── pyproject.toml
├── README.md
├── src/
│   └── my_package/
│       ├── __init__.py
│       └── main.py
└── tests/
    └── test_main.py
```
