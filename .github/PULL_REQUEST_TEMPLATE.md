## What and Why

<!-- Describe what this PR adds or fixes, and link the related issue (e.g. Fixes #12). -->

## Category

- [ ] Bug fix (compile error, edge case, complexity correction)
- [ ] New data structure / algorithm / CP template
- [ ] Java / C++ / Python language port
- [ ] Documentation / curated problem ladder / roadmap
- [ ] CI / tooling / repository governance

## Checklist

- [ ] Code templates compile and run cleanly (`make verify-py`, `make verify-cpp`, `make verify-java`)
- [ ] If any template file (`.py`/`.cpp`/`.java`) was edited, regenerated snippets & registry (`python3 scripts/build_registry.py`)
- [ ] Unit / stress tests added or updated (`make test`)
- [ ] Internal Markdown links verified (`make verify-links`)
- [ ] Existing URLs under `data-structures/`, `algorithms/`, and `utils/` are preserved (no breaking renames)
- [ ] Topic `README.md` includes: When to Use, Complexity Table, Pitfalls, and Curated Problem Ladder (if adding/upgrading a topic)
- [ ] `CHANGELOG.md` (`[Unreleased]`) updated if user-visible
