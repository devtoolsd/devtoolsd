---
name: GNU Make
slug: make
rank: 80
website: https://www.gnu.org/software/make
description: The classic build automation tool that runs commands based on file dependencies in a Makefile, still ubiquitous as a task runner.
tool_type: build
pricing: free
open_source: true
license: GPL-3.0-or-later
docs_url: https://www.gnu.org/software/make/manual
categories: [build-tools]

tags: [build, makefile, c, automation, unix]
platforms: [linux, macos, windows]
languages: [c]
language: c
features:
  - Rebuilds only targets whose dependencies changed
  - Pattern rules and variables
  - Available on almost every Unix system
  - Frequently used as a project task runner
install: |
  # preinstalled on most Linux systems and macOS developer tools
---

Make dates from 1976 and is still everywhere. A Makefile lists targets, their dependencies, and the commands to produce them, and Make rebuilds only what changed. It is the standard way to build C and C++ projects, and the foundation under many larger build systems.

Many developers now use it simply as a shortcut runner, with targets like `make test` and `make lint`. It is available on any machine with a compiler, and that universality is hard to beat.

Its syntax has sharp edges, including tabs-only indentation and confusing variable expansion, and it handles non-file tasks awkwardly. `just` and Task are friendlier for pure command running. For compiling code with real dependency tracking, Make and its descendants remain the baseline.
