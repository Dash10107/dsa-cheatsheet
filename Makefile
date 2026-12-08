.PHONY: help check lint test verify-py verify-cpp verify-java verify-links stats

PYTHON ?= python3

help: ## Show available targets
	@grep -E '^[a-zA-Z0-9_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-16s %s\n", $$1, $$2}'

check: verify-py verify-cpp verify-java verify-links test ## Run all verification checks

verify-py: ## Syntax-check all Python templates and utilities
	$(PYTHON) scripts/verify_templates.py --lang python

verify-cpp: ## Compile-check all C++ templates (-std=c++20 -Wall -Wextra)
	$(PYTHON) scripts/verify_templates.py --lang cpp

verify-java: ## Compile-check all Java templates (javac)
	$(PYTHON) scripts/verify_templates.py --lang java

verify-links: ## Verify all internal Markdown links resolve
	$(PYTHON) scripts/check_links.py

lint: ## Run ruff lint and format checks (requires ruff)
	ruff check .
	ruff format --check .

test: ## Run pytest test suite
	$(PYTHON) -m pytest -q

stats: ## Show live PyPI, npm, VS Code Marketplace & GitHub stats
	$(PYTHON) scripts/fetch_stats.py
