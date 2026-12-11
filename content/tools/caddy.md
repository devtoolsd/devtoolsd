---
name: Caddy
slug: caddy
rank: 78
website: https://caddyserver.com
description: Web server and reverse proxy written in Go that provisions and renews HTTPS certificates automatically.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: caddyserver/caddy
logo: https://github.com/caddyserver.png?size=96
docs_url: https://caddyserver.com/docs
categories: [networking]

tags: [web-server, reverse-proxy, https, go, http3]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Automatic HTTPS by default
  - Short, readable Caddyfile
  - HTTP/3 support
  - JSON API for live configuration changes
  - Plugin system for extra modules
install: |
  brew install caddy
---

Caddy's famous trick is that HTTPS just works. Name a domain in the config and it obtains a certificate, renews it, and redirects HTTP to HTTPS without extra steps. A reverse proxy to a local app is a two-line Caddyfile: the domain, then `reverse_proxy localhost:3000`.

It handles static files, compression, HTTP/3, and load balancing, and a JSON API allows changing configuration while it runs. Plugins add DNS challenges for wildcard certificates and other extras.

It is a great choice for personal servers and small deployments. Nginx still wins on sheer installed base and community knowledge, and some advanced setups need modules that are easier to find there. For most new projects, Caddy removes a lot of toil.
