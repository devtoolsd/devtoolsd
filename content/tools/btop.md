---
name: btop
slug: btop
rank: 60
website: https://github.com/aristocratos/btop
description: Resource monitor with a graphical terminal interface showing CPU, memory, disks, network, and processes with live graphs.
tool_type: cli
pricing: free
open_source: true
license: Apache-2.0
github: aristocratos/btop
docs_url: https://github.com/aristocratos/btop#readme
categories: [cli-utilities, monitoring]

tags: [monitoring, system, tui, cpp, graphs]
platforms: [linux, macos, windows]
languages: [cpp]
language: cpp
features:
  - Live graphs for CPU, memory, network, and disk I/O
  - Process list with filtering and sorting
  - Themes and mouse support
  - Runs in a terminal over SSH
install: |
  brew install btop
---

btop turns system monitoring into something you might leave open on a second monitor. Graphs show CPU usage per core, memory, network throughput, and disk activity, with a process list beside them. Themes and mouse support make it feel more like an app than a utility.

It is written in C++ and runs on Linux, macOS, and several BSDs, and it works over SSH.

It uses more screen space and a bit more CPU than htop, so on tiny servers htop is lighter. For a quick overview of what a machine is doing, btop's visual layout is a pleasure.
