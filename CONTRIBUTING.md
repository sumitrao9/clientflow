# Contributing to Sumit Yadav's Projects

Thank you for your interest in contributing! This guide applies to all repositories under `github.com/sumitrao9`.

## License & Contribution Terms

All repositories use the **ADBLOCK-SYSTEM PROPRIETARY LICENSE** (see `LICENSE` file). By contributing, you agree that your contributions will be licensed under the same terms. You retain copyright to your contributions but grant Sumit Yadav a perpetual, irrevocable, worldwide, royalty-free license to use, modify, distribute, and sublicense your contributions.

## Getting Started

### Prerequisites

- **Git**
- **Node.js 20+** (for TypeScript/JS projects)
- **Python 3.10+** (for Python projects)
- **UV** (modern Python package manager) — `pip install uv`
- **Docker** (for projects with Docker support)

### General Setup

```bash
# Fork the repository on GitHub
# Clone your fork
git clone https://github.com/YOUR_USERNAME/REPO_NAME.git
cd REPO_NAME

# Add upstream remote
git remote add upstream https://github.com/sumitrao9/REPO_NAME.git

# Create a feature branch
git checkout -b feature/your-feature-name
```

### Project-Specific Setup

Each repository has its own setup instructions. Check the project's `README.md` for details:
- **hound** — Python, Playwright, MCP
- **zlibrary-mcp** — TypeScript, Python bridge, MCP
- **clientflow** — Django 5, DRF, PostgreSQL, Docker
- **job-hunter-os** — FastAPI, React, SQLite
- **Arix** — Electron, React, TypeScript, SQLite
- **adblock-system** — Shell, Python
- **python-sdk** — Python, MCP Protocol

## Development Workflow

### 1. Before You Start

- Check existing [Issues](https://github.com/sumitrao9/REPO_NAME/issues) and [Discussions](https://github.com/sumitrao9/REPO_NAME/discussions)
- For significant changes, open an issue first to discuss the approach
- Keep changes focused — one logical change per PR

### 2. Making Changes

- Follow existing code style and patterns in the repository
- Write tests for new functionality
- Update documentation if you change APIs or behavior
- Run linting and tests before committing

### 3. Commit Messages

Use [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:** `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `chore`, `ci`, `build`, `revert`

**Examples:**
```
feat(search): add fuzzy matching for book titles
fix(api): handle empty search results gracefully
docs: update setup instructions for UV
refactor(bridge): extract retry logic into separate module
test(download): add integration tests for download flow
```

### 4. Pull Request Process

1. Push your branch to your fork
2. Open a PR against `sumitrao9/REPO_NAME:main` (or `master`)
3. Fill out the PR template completely
4. Ensure CI passes (tests, linting, type-checking)
5. Address review feedback
6. PR will be merged after approval

### 5. Code Review Guidelines

- Be respectful and constructive
- Focus on code correctness, maintainability, and consistency
- Explain reasoning for requested changes
- Approve when the PR meets quality standards

## Code Style

### General
- Follow existing patterns in each repository
- Use type hints (Python) / TypeScript strict mode
- Write self-documenting code with clear variable names
- Add comments for complex logic only

### Python Projects
- **Formatter:** Ruff (`ruff format`)
- **Linter:** Ruff (`ruff check --fix`)
- **Type Checker:** `mypy` or `pyright` (where configured)
- **Test:** pytest

### TypeScript/JavaScript Projects
- **Formatter:** Prettier
- **Linter:** ESLint
- **Type Checker:** `tsc --noEmit`
- **Test:** Jest or Vitest

### Commit Hooks
Most repos use `lint-staged` / `pre-commit` — hooks run automatically on commit.

## Testing

- Run the project's test suite before submitting
- Add tests for new features and bug fixes
- Aim for meaningful coverage (not just line coverage)
- Integration tests may require credentials — see project README

## Reporting Issues

Use [GitHub Issues](https://github.com/sumitrao9/REPO_NAME/issues) with:
- Clear title and description
- Steps to reproduce
- Expected vs actual behavior
- Environment details (OS, Python/Node version, etc.)
- Relevant logs or screenshots

## Feature Requests

Open an issue with the `enhancement` label describing:
- The problem you're solving
- Proposed solution
- Alternatives considered
- Willingness to implement

## Security

Report security vulnerabilities per [SECURITY.md](SECURITY.md) — email **sumitrao9991@gmail.com**.

## Code of Conduct

See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). We follow the Contributor Covenant.

## Questions?

- Open a [Discussion](https://github.com/sumitrao9/REPO_NAME/discussions)
- Check existing issues and PRs
- Tag `@sumitrao9` in your issue/PR

---

*This contributing guide applies to all repositories under github.com/sumitrao9. Individual projects may have additional requirements in their own CONTRIBUTING.md.*