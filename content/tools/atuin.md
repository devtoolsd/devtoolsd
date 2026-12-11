---
name: Atuin
slug: atuin
rank: 52
website: https://atuin.sh
description: Replaces shell history with a searchable SQLite database that records context and can sync across machines with end-to-end encryption.
tool_type: cli
pricing: freemium
open_source: true
license: MIT
github: atuinsh/atuin
logo: https://github.com/atuinsh.png?size=96
docs_url: https://docs.atuin.sh
categories: [shells]

tags: [history, shell, sqlite, sync, rust]
platforms: [macos, linux]
languages: [rust]
language: rust
features:
  - Full-screen fuzzy search over your history
  - Stores exit code, duration, directory, and host
  - Encrypted sync between machines
  - Works with Bash, Zsh, Fish, and Nushell
install: |
  brew install atuin
---

Atuin upgrades the Ctrl-R experience. Every command is stored in a SQLite database with extra context, such as the directory, exit status, and how long it took, and a full-screen search lets you filter by any of those. Finding that long `kubectl` or `ffmpeg` incantation from last month takes seconds.

An optional sync service shares history across your machines with end-to-end encryption, and you can self-host the server.

Be careful about secrets that end up in commands, since they will be stored too, and Atuin offers filters for that. It is a small change that many people say they would not give up once they have tried it.
