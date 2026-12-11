---
name: just
slug: just
rank: 70
website: https://just.systems
description: Handy command runner that saves and runs project-specific commands from a justfile, with a cleaner syntax than Make.
tool_type: cli
pricing: free
open_source: true
license: CC0-1.0
github: casey/just
docs_url: https://just.systems/man/en
categories: [build-tools]

tags: [task-runner, rust, makefile-alternative, cli]
platforms: [windows, macos, linux]
languages: [rust]
language: rust
features:
  - Recipes with arguments and dependencies
  - Loads .env files and supports shell choices
  - Clear error messages and listing with just --list
  - Single binary
install: |
  brew install just
---

`just` is for the common case where you used Make only to remember commands. A `justfile` has recipes like `test`, `lint`, and `deploy`, each with arguments and optional dependencies, and `just --list` shows them with comments. There are no phony targets and no tab traps.

It reads `.env` files, supports different shells per recipe, and works from subdirectories. It is a single Rust binary, so installing it in CI is trivial.

It does not do dependency tracking by file timestamps, which is where Make still has the edge. If you want a documented, discoverable list of project tasks, just is a pleasure, and a good file also helps coding agents know how to run your project.
