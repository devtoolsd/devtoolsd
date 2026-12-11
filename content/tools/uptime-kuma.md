---
name: Uptime Kuma
slug: uptime-kuma
rank: 62
website: https://uptime.kuma.pet
description: Self-hosted monitoring tool with a polished interface that checks websites, ports, and services and sends notifications.
tool_type: monitoring
pricing: free
open_source: true
license: MIT
github: louislam/uptime-kuma
docs_url: https://github.com/louislam/uptime-kuma/wiki
categories: [monitoring]

tags: [uptime, self-hosted, status-page, notifications, nodejs]
platforms: [linux, macos, windows]
languages: [javascript]
language: javascript
features:
  - HTTP, TCP, ping, DNS, and keyword checks
  - Over ninety notification channels
  - Public status pages
  - Single Docker container
install: |
  docker run -d --restart=always -p 3001:3001 -v uptime-kuma:/app/data --name uptime-kuma louislam/uptime-kuma:1
---

Uptime Kuma is the easy answer to "tell me when my site goes down." Run one container, add monitors for your URLs and ports, pick notification channels such as Slack, Telegram, or email, and it pings you when something fails. A tidy dashboard and public status pages come included.

Self-hosters love it, and it is a great fit for homelabs and small businesses that do not want a monthly bill for pinging a few endpoints.

Run it on a different machine or network from what you monitor, otherwise an outage can take down the monitor too. It does not replace full observability, but as a lightweight uptime tool it is hard to beat.
