---
name: ngrok
slug: ngrok
rank: 66
website: https://ngrok.com
description: Creates secure public URLs that tunnel to a service on your local machine, widely used for webhooks and demos.
tool_type: devops
pricing: freemium
open_source: false
docs_url: https://ngrok.com/docs
categories: [networking, api-tools]

tags: [tunnel, webhooks, localhost, demo, reverse-proxy]
platforms: [macos, linux, windows]
company: ngrok
features:
  - ngrok http 3000 gives a public HTTPS URL
  - Request inspector and replay
  - Authentication and IP restrictions on tunnels
  - Stable domains on paid and free plans
install: |
  brew install ngrok
---

ngrok has been the standard answer to "how do I test this webhook on my laptop?" for a decade. Run `ngrok http 3000` and you get a public HTTPS URL that forwards to your local server, so Stripe, GitHub, or a colleague can reach it. Its inspector shows every request and lets you replay it.

It has grown into an application gateway with authentication, traffic policies, and stable domains for production use as well.

Free tier limits and URL behavior have changed over time. Alternatives include Cloudflare Tunnel, Tailscale Funnel, and open-source tools like frp. Keep tunnels short-lived and protected, since you are exposing a local service to the internet.
