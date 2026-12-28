---
name: Upwatchly
slug: upwatchly
rank: 35
website: https://upwatchly.com/
description: Hosted monitoring for websites, APIs and scheduled jobs, with alerts and public status pages.
tool_type: monitoring
pricing: freemium
open_source: false
logo: https://upwatchly.com/site-icon-512.png
docs_url: https://upwatchly.com/help/
categories: [monitoring]
tags: [uptime, status-page, cron, playwright]
platforms: [web]
features:
  - HTTP status and keyword checks
  - Cron job heartbeats
  - Browser checks with Playwright
  - Alerts via email, Telegram, Slack and Discord
company: Upwatchly
featured: false
---

Upwatchly checks a URL on a schedule and alerts you when a request fails or a phrase disappears from the response. For example, a store might still return HTTP 200 while showing a maintenance page. Checking for the product name catches that case. For a page that builds its content in JavaScript, use a browser check.

The free plan covers 20 monitors at five minute intervals and one status page. It suits small teams that want external checks without running a monitoring server. For one minute checks or recurring browser tests you need a paid plan. Teams that need to host the monitoring service themselves can look at Uptime Kuma.
