---
name: Ruff
slug: ruff
rank: 88
website: https://docs.astral.sh/ruff
description: Extremely fast Python linter and code formatter written in Rust, replacing Flake8, isort, Black, and more.
tool_type: build
pricing: free
open_source: true
license: MIT
github: astral-sh/ruff
logo: https://github.com/astral-sh.png?size=96
docs_url: https://docs.astral.sh/ruff
categories: [code-quality]

tags: [python, linter, formatter, rust, static-analysis]
platforms: [windows, macos, linux]
languages: [rust]
language: python
features:
  - Hundreds of lint rules from Flake8 and its plugins
  - Formatter compatible with Black
  - Import sorting and automatic fixes
  - Configured in pyproject.toml
install: |
  uv tool install ruff
---

Ruff does the work of Flake8, isort, pyupgrade, and Black in one tool that finishes in a fraction of a second. It reimplements hundreds of rules from popular plugins, fixes many of them automatically, and formats code in a Black-compatible style. Large Python projects such as pandas and FastAPI adopted it quickly.

Its speed changes habits. Checks run on every save and in pre-commit without anyone complaining about the delay, and CI steps shrink from minutes to seconds.

It comes from Astral, the maker of uv, which OpenAI announced it would acquire in 2026, with both tools expected to stay open source. Ruff does not do type checking, so pair it with mypy, pyright, or Astral's ty.
