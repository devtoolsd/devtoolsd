---
name: tmux
slug: tmux
rank: 90
website: https://github.com/tmux/tmux
description: Terminal multiplexer that lets you run multiple sessions, windows, and panes and keep them alive after you disconnect.
tool_type: cli
pricing: free
open_source: true
license: ISC
github: tmux/tmux
logo: https://github.com/tmux.png?size=96
docs_url: https://github.com/tmux/tmux/wiki
categories: [terminals]

tags: [terminal, multiplexer, ssh, sessions, c]
platforms: [macos, linux]
languages: [c]
language: c
features:
  - Detach and reattach sessions, even over SSH
  - Windows and panes in one terminal
  - Scriptable with a prefix key and config file
  - Plugin manager and a large community of themes
install: |
  brew install tmux
---

tmux solves two problems: your SSH connection dropping and your terminal being a single view. Start a session, run a long job or a dev server, detach, and come back later from anywhere. Windows and panes let you arrange editor, logs, and shell in one place.

Everything is controlled by a prefix key, `Ctrl-b` by default, followed by a command. A `.tmux.conf` file changes bindings and appearance, and tpm adds plugins.

It is a staple of server work and a natural partner for coding agents, since several agent sessions can run in separate panes. Zellij offers friendlier defaults, and modern terminals have built-in splits, but tmux's availability on every server keeps it relevant.
