---
name: pre-commit
slug: pre-commit
rank: 74
website: https://pre-commit.com
description: Framework for managing Git hooks across languages, running linters and formatters on staged files before every commit.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: pre-commit/pre-commit
docs_url: https://pre-commit.com
categories: [version-control, code-quality]

tags: [git-hooks, linting, formatting, python, ci]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Hooks listed in a .pre-commit-config.yaml file
  - Runs only on files you staged
  - Large registry of community hooks
  - Same config can run in CI
install: |
  pip install pre-commit
  pre-commit install
---

pre-commit solves the problem of hooks that live in one person's `.git/hooks` folder. You declare hooks in a YAML file that is committed with the project, run `pre-commit install`, and everyone gets the same checks before each commit. It pulls each hook from its own repository, creating isolated environments so tools in different languages do not clash.

The registry covers formatters, linters, secret scanners, and plenty of small utilities like trailing whitespace fixers. Running the same config in CI guarantees nobody bypasses it with `--no-verify`.

Slow hooks annoy people, so keep the set fast and move heavy checks to CI. If you want something faster for a single ecosystem, Lefthook and Husky are alternatives, but pre-commit's language-agnostic approach is hard to beat.
