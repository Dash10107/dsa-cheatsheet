# Maintainers

| GitHub | Areas |
| :--- | :--- |
| [@Dash10107](https://github.com/Dash10107) | Repository owner: architecture, Python/C++ templates, CP kit, releases, CI, and governance |

Review requests are routed automatically via [`.github/CODEOWNERS`](./.github/CODEOWNERS).

## How Changes Are Accepted

- Every change goes through a pull request against `main` (or a stacked feature branch when explicitly coordinated).
- Pull requests are **squash-merged** once all CI checks pass (Python lint & tests, C++20 compilation, Java compilation, Markdown link verification) and a maintainer approves.
- Changes that alter directory URLs under `data-structures/`, `algorithms/`, or `utils/` require explicit maintainer review to avoid breaking indexed links.

## Becoming a Maintainer

Contributors with a consistent track record of clean, well-tested pull requests (for example maintaining Java ports, C++ templates, or algorithm modules) may be invited to join as area maintainers.
