.PHONY: setup install-deps install-hooks lint format check check-staged test clean update help

# One-command setup - installs everything needed
setup: install-deps install-hooks
	@echo "✅ Development environment ready!"
	@echo "💡 Try: make check (run all checks) or make format (format code)"

# Install all development dependencies using Poetry
install-deps:
	@echo "📦 Installing development dependencies with Poetry..."
	@if ! command -v poetry >/dev/null 2>&1; then \
		echo "❌ Poetry not found. Please install Poetry first: https://python-poetry.org/docs/#installation"; \
		exit 1; \
	fi
	@echo "Adding pre-commit tools (will skip if already present)..."
	@poetry add --group dev pre-commit commitizen ruff mypy
	@poetry install
	@echo "✅ Dependencies installed"

# Install pre-commit hooks
install-hooks:
	@echo "🔧 Installing pre-commit hooks..."
	@if ! poetry run which pre-commit >/dev/null 2>&1; then \
		echo "📦 Installing dependencies first..."; \
		$(MAKE) install-deps; \
	fi
	@poetry run pre-commit install
	@poetry run pre-commit install --hook-type commit-msg
	@poetry run pre-commit install --hook-type pre-push
	@echo "✅ Pre-commit hooks installed"

# Run linters directly
lint:
	@echo "🔍 Running linters..."
	@if ! poetry run which ruff >/dev/null 2>&1; then \
		echo "📦 Installing dependencies first..."; \
		$(MAKE) install-deps; \
	fi
	@poetry run ruff check .
	@poetry run mypy .

# Format code directly
format:
	@echo "🎨 Formatting code..."
	@if ! poetry run which ruff >/dev/null 2>&1; then \
		echo "📦 Installing dependencies first..."; \
		$(MAKE) install-deps; \
	fi
	@poetry run ruff format .
	@poetry run ruff check --fix .

# Run all pre-commit checks on all files
check:
	@echo "🧪 Running all pre-commit checks on all files..."
	@if ! poetry run which pre-commit >/dev/null 2>&1; then \
		echo "📦 Installing dependencies first..."; \
		$(MAKE) install-deps; \
	fi
	@if ! test -f .git/hooks/pre-commit; then \
		echo "🔧 Installing hooks first..."; \
		$(MAKE) install-hooks; \
	fi
	@poetry run pre-commit run --all-files

# Run pre-commit checks on staged files only (typical workflow)
check-staged:
	@echo "🧪 Running pre-commit checks on staged files..."
	@if ! poetry run which pre-commit >/dev/null 2>&1; then \
		echo "📦 Installing dependencies first..."; \
		$(MAKE) install-deps; \
	fi
	@if ! test -f .git/hooks/pre-commit; then \
		echo "🔧 Installing hooks first..."; \
		$(MAKE) install-hooks; \
	fi
	@poetry run pre-commit run

# Run tests (if available)
test:
	@echo "🧪 Running tests..."
	@if poetry run which pytest >/dev/null 2>&1; then \
		poetry run pytest; \
	else \
		echo "💡 pytest not found. Add it with: poetry add --group dev pytest"; \
	fi

# Update all hooks to latest versions
update:
	@echo "⬆️ Updating pre-commit hooks..."
	@poetry run pre-commit autoupdate
	@poetry update

# Clean up cache files
clean:
	@echo "🧹 Cleaning up..."
	@find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	@find . -name "*.pyc" -delete 2>/dev/null || true
	@rm -rf .pytest_cache .mypy_cache .ruff_cache .coverage 2>/dev/null || true

# Show available commands
help:
	@echo "🛠️  Available commands:"
	@echo "  setup         - Complete development environment setup (recommended)"
	@echo "  install-deps  - Install development dependencies with Poetry"
	@echo "  install-hooks - Install pre-commit hooks (installs deps if needed)"
	@echo "  lint          - Run linters directly (installs deps if needed)"
	@echo "  format        - Format code directly (installs deps if needed)"
	@echo "  check         - Run pre-commit checks on ALL files (installs deps+hooks if needed)"
	@echo "  check-staged  - Run pre-commit checks on STAGED files only (typical workflow)"
	@echo "  test          - Run tests"
	@echo "  update        - Update hooks and dependencies"
	@echo "  clean         - Clean up cache files"
	@echo ""
	@echo "💡 Note: lint/format run tools directly, check runs via pre-commit hooks"
	@echo "💡 Use check-staged after making changes, check for full project validation"
