# Contributing Guide

Thank you for your interest in contributing! This guide covers the essential workflow for contributing to this project.

## 🚀 Quick Start

### Prerequisites
• **Python 3.12+**
• **Poetry**
• **Git**

### Initial Setup

**1. Fork and clone the repository**

```bash
git clone <your-fork-url>
cd <repository-name>
```

**2. Set up development environment**

```bash
make setup
```

## 🛠️ Development Commands

```bash
make setup          # Complete development environment setup
make format         # Format code with Ruff
make lint           # Run linters and type checking
make check          # Run all pre-commit hooks on entire project
make check-staged   # Run pre-commit hooks on staged files only (typical workflow)
make test           # Run tests
make clean          # Clean up cache files
make help           # Show all available commands
```

## 🔄 Git Workflow

### Making Changes

**1. Create a feature branch**

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

**2. Make your changes and stage them**

```bash
# Make your code changes
# ...

# Stage your changes
git add .

# Check staged files before committing (fast!)
make check-staged
```

**3. Commit your changes**

```bash
# Use commitizen for guided commit messages (recommended)
poetry run cz commit

# Or write conventional commits manually
git commit -m "feat: add new feature description"
```

**4. Push and create pull request**

```bash
git push origin feature/your-feature-name
```

### Development Workflow Tips

```bash
# Typical daily workflow:
git add .                    # Stage your changes
make check-staged           # Quick check on staged files only
git commit -m "feat: ..."   # Commit if checks pass

# Before submitting PR:
make check                  # Full project validation
```

## 📝 Commit Message Guidelines

We use Conventional Commits format:

```
<type>[optional scope]: <description>
```

### Types
• **feat**: New feature   • **fix**: Bug fix   • **docs**: Documentation changes   • **refactor**: Code refactoring   • **test**: Adding or updating tests   • **chore**: Maintenance tasks

### Examples

```bash
feat: add data validation pipeline
fix: resolve memory leak in batch processing
docs: update API documentation
refactor: extract common utilities
test: add integration tests
chore: update dependencies
```

### Using Commitizen

For guided commit message creation:

```bash
poetry run cz commit
```

## 🔍 Pull Request Process

### Before Submitting

**1. Ensure your branch is up to date**

```bash
git checkout main
git pull upstream main
git checkout your-feature-branch
git rebase main
```

**2. Run full project checks**

```bash
make check
```

### Pull Request Guidelines

• **Title**: Use conventional commit format
• **Description**: Explain what changes you made and why
• **Ensure CI passes**: All automated checks must pass

**💡 Info**   That's it! Keep it simple and focused on the workflow. 🚀
