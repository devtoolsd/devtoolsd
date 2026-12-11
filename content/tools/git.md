---
name: Git
slug: git
rank: 99
website: https://git-scm.com
description: The distributed version control system behind nearly every software project, created by Linus Torvalds for the Linux kernel.
tool_type: cli
pricing: free
open_source: true
license: GPL-2.0-only
github: git/git
docs_url: https://git-scm.com/doc
categories: [version-control]

tags: [vcs, distributed, branching, collaboration, c]
platforms: [windows, macos, linux]
languages: [c]
language: c
features:
  - Full local history, so most operations work offline
  - Cheap branching and merging
  - Content-addressed storage that detects corruption
  - Hooks, worktrees, and sparse checkout for large repos
  - Works with every hosting service and CI system
install: |
  brew install git
  # Debian and Ubuntu
  sudo apt install git
---

Linus Torvalds wrote Git in 2005 after the Linux kernel lost access to its previous version control system, and he had a working tool within weeks. Its core idea is simple: every clone is a complete repository, commits are immutable snapshots identified by hash, and branches are just movable pointers. That design made branching nearly free, which changed how teams work.

Everything in modern development assumes it. GitHub, GitLab, CI systems, package managers that pull from repositories, and most coding agents all speak Git. The command line has a reputation for awkward naming, and newer commands like `git switch` and `git restore` smooth over some of that.

You will spend years discovering corners of it. Learn the staging area, interactive rebase, `reflog` for recovering from mistakes, and worktrees for running several branches at once. Pair it with a good terminal UI like lazygit if the raw commands slow you down.
