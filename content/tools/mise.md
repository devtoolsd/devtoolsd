---
name: mise
slug: mise
rank: 66
website: https://mise.jdx.dev
description: Polyglot tool version manager, environment variable loader, and task runner, replacing asdf, nvm, and pyenv with one fast binary.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: jdx/mise
docs_url: https://mise.jdx.dev
categories: [package-managers, dev-environments]

tags: [version-manager, rust, tasks, env, asdf-alternative]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - Installs Node, Python, Go, Java, and hundreds of other tools
  - mise.toml pins versions per project
  - Loads environment variables per directory
  - Built-in task runner
install: |
  brew install mise
---

mise, formerly rtx, handles the question of which version of every tool a project needs. A `mise.toml` file lists Node 22, Python 3.13, Terraform 1.x, and when you enter the directory the right versions are active. It can also set environment variables and define tasks, so it covers part of what direnv and Make do.

It is written in Rust and does not rely on shims by default, which makes it fast. It reads existing `.nvmrc`, `.python-version`, and `.tool-versions` files, so migration from asdf or nvm is gentle.

If you use a mix of languages on one machine, having a single tool for all of them is convenient. Language-specific tools like uv or rustup may still give you finer control, and mise can delegate to them.
