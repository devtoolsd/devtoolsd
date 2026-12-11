---
name: Tailscale
slug: tailscale
rank: 82
website: https://tailscale.com
description: Mesh VPN built on WireGuard that connects your devices and servers into a private network with almost no configuration.
tool_type: devops
pricing: freemium
open_source: true
license: BSD-3-Clause
github: tailscale/tailscale
logo: https://github.com/tailscale.png?size=96
docs_url: https://tailscale.com/kb
categories: [networking, security]

tags: [vpn, wireguard, zero-trust, networking, ssh]
platforms: [macos, linux, windows]
company: Tailscale
languages: [go]
language: go
features:
  - Devices join a private tailnet after signing in
  - Direct peer-to-peer connections with NAT traversal
  - ACLs, SSH, and MagicDNS
  - Subnet routers and exit nodes
  - Free plan for personal use
install: |
  brew install tailscale
---

Tailscale makes connecting your machines feel trivial. Install it on a laptop, a home server, and a cloud VM, log in with your identity provider, and they can reach each other by name as though on one network, with traffic encrypted through WireGuard. It handles NAT traversal so you rarely open ports.

Developers use it to reach a dev server from a phone, share a staging environment with teammates, SSH into machines without managing keys, and lock services behind private access. Access control lists define who can talk to what.

The coordination server is a hosted service, though the open-source Headscale project offers a self-hosted alternative. The client code is open source. For personal setups and small teams, the free tier is generous and the time savings are large.
