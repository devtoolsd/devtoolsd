---
name: direnv
slug: direnv
rank: 64
website: https://direnv.net
description: Loads and unloads environment variables automatically as you enter and leave project directories.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: direnv/direnv
logo: https://github.com/direnv.png?size=96
docs_url: https://direnv.net
categories: [shells, dev-environments]

tags: [environment, shell, nix, secrets, productivity]
platforms: [macos, linux]
languages: [go]
language: go
features:
  - .envrc files define variables and PATH changes per directory
  - Requires explicit direnv allow before running a file
  - Integrates with Nix, asdf, and mise
  - Hooks into Bash, Zsh, Fish, and others
install: |
  brew install direnv
---

direnv runs a small file called `.envrc` whenever you enter a directory, so environment variables, PATH changes, and tool versions switch automatically per project. You stop exporting `DATABASE_URL` by hand and stop leaking one project's settings into another.

Safety comes from an explicit step: you must run `direnv allow` on a file before it will execute, and again if it changes. It pairs well with Nix flakes and mise for fully reproducible shells.

Do not commit secrets in `.envrc`, and keep the file small. Tools like mise now offer similar behavior, but direnv's simple model has kept it popular for years.
