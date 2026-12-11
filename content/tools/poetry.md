---
name: Poetry
slug: poetry
rank: 62
website: https://python-poetry.org
description: Python dependency management and packaging tool that uses pyproject.toml and a lockfile for reproducible environments.
tool_type: build
pricing: free
open_source: true
license: MIT
github: python-poetry/poetry
logo: https://github.com/python-poetry.png?size=96
docs_url: https://python-poetry.org/docs
categories: [package-managers]

tags: [python, packaging, dependencies, lockfile, pyproject]
platforms: [windows, macos, linux]
languages: [python]
language: python
features:
  - Resolves dependencies and writes poetry.lock
  - Creates and manages virtual environments
  - Builds and publishes packages to PyPI
  - Dependency groups for dev and docs requirements
install: |
  pipx install poetry
---

Poetry was the first tool to bring a modern, lockfile-based workflow to mainstream Python. You describe dependencies in `pyproject.toml`, run `poetry add`, and it resolves versions, writes a lockfile, and manages a virtual environment. Publishing to PyPI is a single command.

For years it was the sensible default for application and library projects. Version 2 adopted the standard project metadata format, which improved interoperability.

uv has overtaken it in speed and momentum, and many teams are migrating. Poetry remains stable and widely used, with a mature plugin system, and there is no urgency to leave if it works for you. For new projects, compare it with uv before deciding.
