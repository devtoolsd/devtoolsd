---
name: Windows Subsystem for Linux
slug: wsl
rank: 70
website: https://learn.microsoft.com/windows/wsl
description: Microsoft's compatibility layer that runs a real Linux environment inside Windows, with GPU access, systemd, and VS Code integration.
tool_type: runtime
pricing: free
open_source: true
license: MIT
github: microsoft/WSL
logo: https://github.com/microsoft.png?size=96
docs_url: https://learn.microsoft.com/windows/wsl
categories: [dev-environments]
tags: [linux, windows, virtualization, ubuntu, docker]
platforms: [windows]
company: Microsoft
languages: [cpp]
language: cpp
features:
  - Runs Ubuntu, Debian, and other distributions
  - Real Linux kernel in a lightweight VM
  - Access to Windows files and GPUs
  - Integrates with Windows Terminal and VS Code
install: |
  wsl --install
---

WSL 2 changed Windows from an awkward place to develop for Linux into a comfortable one. A single command installs a Linux distribution, which runs on a genuine Linux kernel, and you work in it from Windows Terminal or VS Code.

Docker Desktop and many AI tools run inside it. Microsoft open-sourced the project in 2025. File access across the boundary is slower than within each side, so keep projects in the Linux filesystem for best performance.
