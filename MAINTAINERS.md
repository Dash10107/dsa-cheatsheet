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

1. Sign in with your Microsoft account at <https://marketplace.visualstudio.com/manage>, click **Create publisher**, and use **ID: `dash10107`** and **Name: `Daksh Jain`**. If the ID is taken, choose an available one and update `publisher` in `vscode-extension/package.json` to match.
2. Open that publisher's **Trusted Publishing** tab and create a policy with repository owner `Dash10107`, repository `dsa-cheatsheet`, workflow `vscode-extension.yml`, and environment `vscode-marketplace`. Use the exact capitalization of your GitHub owner name.
3. In GitHub **Settings → Environments**, create `vscode-marketplace`. Add an **environment variable**, `VSCE_TRUSTED_PUBLISHING`, with value `true` once the policy is configured. The workflow uses OIDC; no `VSCE_PAT` secret is needed. Microsoft retired global Azure DevOps PATs on December 1, 2026; see the [official publishing guide](https://code.visualstudio.com/api/working-with-extensions/publishing-extension#publish-with-github-actions-and-trusted-publishing).
4. For Open VSX, sign in at <https://open-vsx.org>, accept its publisher agreement, create a namespace matching `publisher` in `vscode-extension/package.json` (`dash10107` by default) and an access token, and save that token as the **environment secret** `OVSX_PAT`. This is a separate registry and remains optional.
5. After the release branch is merged, open **Actions → VS Code Extension → Run workflow**, select `main`, and run it. Marketplace publishing is skipped until the variable is enabled; Open VSX publishing is skipped until its token is set.

### Google Search Console and social preview

The URL-prefix property is `https://dash10107.github.io/dsa-cheatsheet/`. Its Google verification file lives at `docs/google5a908ca1747aaac4.html`; `scripts/prepare_docs.py` copies it unchanged to the generated site root. After the Docs workflow deploys, open <https://dash10107.github.io/dsa-cheatsheet/google5a908ca1747aaac4.html>, then click **Verify** in Search Console. Submit `sitemap.xml` for this property. Keep the verification file in place after verification.

The README and docs home page embed the banner and illustrative demo from `docs/images/`. To set GitHub's repository link preview too, upload `docs/images/social-preview.png` under **Settings → General → Social preview**. GitHub's social preview setting is separate from README images.

To build and try the extension locally:

```bash
python3 scripts/build_vscode_extension.py
cd vscode-extension && npx --yes @vscode/vsce@4 package
code --install-extension dsa-templates-*.vsix
```

## Tracking Downloads & Traffic

Run `make stats` (or `python3 scripts/fetch_stats.py`) locally to print live numbers across **PyPI**, **npm**, **Visual Studio Marketplace**, and **GitHub** (including 14-day views & clones when `gh` is logged in).

In GitHub, [`.github/workflows/stats.yml`](./.github/workflows/stats.yml) also runs every Monday (and on manual **Run workflow**) to publish a formatted table into the Actions job summary.

Direct dashboards:
- **PyPI downloads:** [pepy.tech/projects/dsa-templates](https://pepy.tech/projects/dsa-templates) · [pypistats.org/packages/dsa-templates](https://pypistats.org/packages/dsa-templates)
- **npm downloads:** [npm-stat.com](https://npm-stat.com/charts.html?package=dsa-templates) · [npmjs.com/package/dsa-templates](https://www.npmjs.com/package/dsa-templates)
- **VS Code Marketplace installs:** [Publisher Hub](https://marketplace.visualstudio.com/manage/publishers/dash10107/extensions/dsa-templates/hub)
- **GitHub repo traffic:** [Insights → Traffic](https://github.com/Dash10107/dsa-cheatsheet/graphs/traffic)
- **Docs site search traffic:** [Google Search Console](https://search.google.com/search-console)

## Becoming a Maintainer

Contributors with a consistent track record of clean, well-tested pull requests (for example maintaining Java ports, C++ templates, or algorithm modules) may be invited to join as area maintainers.
