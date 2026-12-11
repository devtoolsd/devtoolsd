---
name: htop
slug: htop
rank: 68
website: https://htop.dev
description: Interactive process viewer for Unix systems with color, scrolling, and the ability to sort, search, and kill processes.
tool_type: cli
pricing: free
open_source: true
license: GPL-2.0-or-later
github: htop-dev/htop
logo: https://github.com/htop-dev.png?size=96
docs_url: https://htop.dev
categories: [cli-utilities, monitoring]

tags: [processes, monitoring, terminal, system, c]
platforms: [linux, macos]
languages: [c]
language: c
features:
  - Per-core CPU and memory bars
  - Scroll, search, and filter the process list
  - Tree view and sort by any column
  - Kill or renice processes with a keypress
install: |
  brew install htop
---

htop is the friendlier cousin of `top`. It shows per-core CPU bars, memory, and swap at the top, with a scrollable list of processes below that you can sort, filter, and signal. Tree view reveals which process spawned which, handy for tracking down a runaway child.

It is available on nearly every Linux distribution and macOS through package managers, and installing it should be one of your first steps on a new server.

For more detail and prettier graphs, btop offers a richer display, and tools like `perf` and `strace` dig deeper. For a quick look at what is hogging the machine, htop is the usual first stop.
