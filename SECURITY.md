# Security Policy

## Supported Versions

Only the latest release on the `main`/`master` branch receives security updates.

| Version | Supported          |
| ------- | ------------------ |
| Latest  | ✅ Yes             |
| Older   | ❌ No              |

## Reporting a Vulnerability

**Do NOT open a public issue for security vulnerabilities.**

Email security issues to: **sumitrao9991@gmail.com**

Include:
- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Any suggested fix (optional)

We will:
1. Acknowledge receipt within 48 hours
2. Assess the vulnerability within 7 days
3. Keep you informed of progress
4. Credit you in the fix (unless you prefer anonymity)

## Disclosure Policy

- We follow coordinated disclosure
- Fixes released before public disclosure
- Credit given to reporters (with permission)
- CVE requested for significant vulnerabilities

## Security Best Practices for Contributors

- Never commit secrets, API keys, or credentials
- Use `.env` files (gitignored) for local configuration
- Review dependencies for known vulnerabilities (`npm audit`, `pip-audit`, `uv pip audit`)
- Follow principle of least privilege in code
- Sanitize all user inputs
- Use parameterized queries (no string interpolation in SQL)
- Keep dependencies updated

## Scope

This policy covers all repositories under `github.com/sumitrao9`:
- hound
- zlibrary-mcp
- clientflow
- job-hunter-os
- Arix
- adblock-system
- python-sdk
- portfolio
- And all other repositories

## Contact

Security contact: **sumitrao9991@gmail.com**

PGP Key: Available on request