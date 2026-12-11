---
name: Coolify
slug: coolify
rank: 56
website: https://coolify.io
description: Open-source, self-hostable alternative to Heroku and Netlify that deploys apps, databases, and services on your own servers.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: coollabsio/coolify
logo: https://github.com/coollabsio.png?size=96
docs_url: https://coolify.io/docs
categories: [paas-hosting]

tags: [self-hosted, paas, docker, deployment, heroku-alternative]
platforms: [linux]
languages: [php]
language: php
features:
  - Deploy from Git, Dockerfile, or Docker Compose
  - One-click databases and many open-source apps
  - Automatic HTTPS and backups
  - Manages multiple servers over SSH
install: |
  curl -fsSL https://cdn.coollabs.io/coolify/install.sh | bash
---

Coolify gives you a PaaS-like experience on a server you own. Install it on a cheap VPS, connect your Git repository, and it builds and deploys your app, issues certificates, and sets up databases and backups. It can manage several servers from one dashboard and has a catalog of self-hostable apps.

For indie developers paying too much for hosted platforms, running Coolify on Hetzner or DigitalOcean is a popular way to cut costs while keeping a friendly interface.

You are responsible for the server, security updates, and backups, and the project is still maturing. Read the docs on securing the control panel before exposing it. It suits people comfortable with Linux who want convenience without monthly platform bills.
