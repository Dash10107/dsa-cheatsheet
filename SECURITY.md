# Security Policy

## Supported Versions

Security fixes apply to the latest commit on `main`.

## Reporting a Vulnerability

**Please do not report security vulnerabilities in public GitHub issues.**

Report them privately through GitHub:
**Security → Advisories → Report a vulnerability** on
[Dash10107/dsa-cheatsheet](https://github.com/Dash10107/dsa-cheatsheet/security/advisories/new).

If private vulnerability reporting is unavailable, email the maintainer at `virustechhacks@gmail.com`.

Please include:

- The affected file, script, or workflow
- Minimal steps to reproduce
- Expected impact

We aim to acknowledge reports within 7 days and keep you updated until resolved.

## Scope

In scope:

- GitHub Actions workflows (`.github/workflows/`) and automation scripts (`scripts/`)
- Code execution or supply-chain issues in build/test tooling
- Secrets or sensitive personal data accidentally committed to the repository

Out of scope:

- Algorithmic complexity bugs or edge-case failures in DSA/CP templates (please open a regular **Bug report** issue for those)
