---
name: VeyShell
slug: veyshell
rank: 14
website: https://veyshell.tech/
description: A Windows SSH client that pairs each terminal with an SFTP file browser and live server metrics.
tool_type: devops
pricing: free
open_source: true
license: GPL-3.0-only
github: 1atex/VeyShell
logo: https://veyshell.tech/assets/veyra.svg
docs_url: https://github.com/1atex/VeyShell#readme
categories: [terminals, networking]
tags: [ssh, sftp, terminal, windows, port-forwarding]
platforms: [windows]
languages: [rust]
language: rust
features:
  - Tabbed SSH sessions with an SFTP pane
  - File transfers between remote hosts over SSH
  - Copy output from the last command or several recent commands
  - CPU, memory, disk and network metrics
---

VeyShell opens a terminal and a file browser for the same SSH host. For example, you can drag a configuration file from Windows Explorer into the remote directory, run a syntax check in the terminal and copy just the output of that check into a ticket.

It suits Windows users who regularly switch between several Linux servers. You can run a command on selected hosts and compare their resource usage. If you only need an occasional shell prompt, the OpenSSH client in Windows covers that use case. VeyShell currently runs on Windows x64.
