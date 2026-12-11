---
name: Cloudflare Tunnel
slug: cloudflared
rank: 58
website: https://developers.cloudflare.com/cloudflare-one/connections/connect-networks
description: Daemon that creates an outbound-only encrypted tunnel from your server or laptop to Cloudflare, exposing services without opening ports.
tool_type: devops
pricing: freemium
open_source: true
license: Apache-2.0
github: cloudflare/cloudflared
logo: https://github.com/cloudflare.png?size=96
docs_url: https://developers.cloudflare.com/cloudflare-one/connections/connect-networks
categories: [networking, security]
tags: [tunnel, zero-trust, cloudflare, reverse-proxy, self-hosting]
platforms: [macos, linux, windows]
company: Cloudflare
languages: [go]
language: go
features:
  - Outbound connections only, no inbound firewall rules
  - Publish internal web apps and SSH under your domain
  - Pair with Cloudflare Access for login in front of services
  - Free to use for individuals
install: |
  brew install cloudflared
---

Cloudflare Tunnel solves the problem of reaching a service behind a home router or corporate firewall. You run `cloudflared` next to it, and it connects out to Cloudflare, which then routes requests to the service under a hostname you control.

It is popular in homelabs and for quick demos, and Cloudflare Access can add an identity check in front. Traffic passes through Cloudflare, so consider the trust involved. Tailscale is an alternative when you want private networking instead of public access.
