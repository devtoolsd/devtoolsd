---
name: Bitwarden
slug: bitwarden
rank: 64
website: https://bitwarden.com
description: Open-source password manager that can be self-hosted, with a CLI and a Secrets Manager product for developers.
tool_type: security
pricing: freemium
open_source: true
license: GPL-3.0 and AGPL-3.0
github: bitwarden/server
logo: https://github.com/bitwarden.png?size=96
docs_url: https://bitwarden.com/help
categories: [security]

tags: [passwords, open-source, self-hosted, cli, secrets-manager]
platforms: [windows, macos, linux, web]
company: Bitwarden
languages: [csharp]
language: csharp
features:
  - Free tier with unlimited passwords and devices
  - Browser extensions and mobile apps
  - bw CLI for scripting
  - Secrets Manager for application secrets
  - Self-hosting with Docker
install: |
  brew install bitwarden-cli
---

Bitwarden gives you a full password manager, with browser extensions, mobile apps, and a command-line interface, and the clients and server code are open for inspection. The free tier is generous, and paid plans add team features and a Secrets Manager for storing machine secrets.

You can self-host the server with Docker, which attracts people who want control, and security audits are published.

The interface is plainer than 1Password's, and some advanced features are less polished. For individuals who want an open-source option and for teams on a budget, it is an excellent choice.
