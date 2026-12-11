---
name: uv
slug: uv
rank: 90
website: https://docs.astral.sh/uv
description: Extremely fast Python package and project manager written in Rust, replacing pip, virtualenv, and pyenv in one tool.
tool_type: build
pricing: free
open_source: true
license: MIT OR Apache-2.0
github: astral-sh/uv
logo: https://github.com/astral-sh.png?size=96
docs_url: https://docs.astral.sh/uv
categories: [package-managers]

tags: [python, packages, rust, virtualenv, lockfile]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - Installs packages dramatically faster than pip
  - Manages Python versions, virtual environments, and lockfiles
  - uv run executes scripts with inline dependency metadata
  - Workspaces and tool installation with uvx
install: |
  curl -LsSf https://astral.sh/uv/install.sh | sh
---

uv, from Astral, took the Python world by surprise. Written in Rust, it resolves and installs dependencies many times faster than pip, and it consolidates what used to be a pile of tools: it creates virtual environments, installs Python interpreters, produces a cross-platform lockfile, and runs scripts. `uv add requests` just works.

Its `uvx` command runs a tool in a throwaway environment, a replacement for pipx, and scripts can declare their own dependencies in a comment block. Companies moved CI to it for the time savings alone.

OpenAI announced in March 2026 that it would acquire Astral, with the tools staying open source under their permissive licenses. That adds some uncertainty about long-term stewardship, though the code is MIT or Apache licensed and could be forked. For new Python projects, uv is now the recommended starting point for most people.
