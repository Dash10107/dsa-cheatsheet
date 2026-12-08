# Maintainers

| GitHub | Areas |
| :--- | :--- |
| [@Dash10107](https://github.com/Dash10107) | Repository owner: architecture, Python/C++ templates, CP kit, releases, CI, and governance |

Review requests are routed automatically via [`.github/CODEOWNERS`](./.github/CODEOWNERS).

## How Changes Are Accepted

- Every change goes through a pull request against `main` (or a stacked feature branch when explicitly coordinated).
- Pull requests are **squash-merged** once all CI checks pass (Python lint & tests, C++20 compilation, Java compilation, Markdown link verification) and a maintainer approves.
- Changes that alter directory URLs under `data-structures/`, `algorithms/`, or `utils/` require explicit maintainer review to avoid breaking indexed links.

## Releasing

1. Bump the version in `pyproject.toml`, `package.json`, `dsa_cli/__init__.py` and `vscode-extension/package.json` (a test fails if they differ), move the `[Unreleased]` notes in `CHANGELOG.md` under the new version, and merge the PR.
2. Create a GitHub release with tag `vX.Y.Z` targeting `main`. Publishing it starts two workflows:
   - [`publish.yml`](./.github/workflows/publish.yml) publishes `dsa-templates` to PyPI and npm (OIDC trusted publishing, no tokens stored).
   - [`vscode-extension.yml`](./.github/workflows/vscode-extension.yml) publishes the snippets extension to the Visual Studio Marketplace and Open VSX.

### One-time setup for the VS Code extension

The extension is published as `dash10107.dsa-templates`. Before the first release:

1. Create the `dash10107` publisher at <https://marketplace.visualstudio.com/manage> (if that ID is taken, change `publisher` in `vscode-extension/package.json`).
2. Create an Azure DevOps personal access token with the **Marketplace → Manage** scope and *All accessible organizations*.
3. Create an account at <https://open-vsx.org>, sign the publisher agreement, create an access token, and run `npx ovsx create-namespace dash10107 -p <token>` once.
4. In GitHub, create the environment `vscode-marketplace` (Settings → Environments) and add the secrets `VSCE_PAT` and `OVSX_PAT`. A registry is skipped, not failed, if its token is missing.

To build and try the extension locally:

```bash
python3 scripts/build_vscode_extension.py
cd vscode-extension && npx --yes @vscode/vsce@4 package
code --install-extension dsa-templates-*.vsix
```

## Becoming a Maintainer

Contributors with a consistent track record of clean, well-tested pull requests (for example maintaining Java ports, C++ templates, or algorithm modules) may be invited to join as area maintainers.
