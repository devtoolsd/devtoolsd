---
name: Tornado
slug: tornado
rank: 40
language: python
description: Python web framework and asynchronous networking library built for long-lived connections such as WebSockets, originally developed at FriendFeed.
logo: https://github.com/tornadoweb.png?size=96
website: https://www.tornadoweb.org
github: tornadoweb/tornado
year: 2009
pricing: free
open_source: true
license: Apache-2.0
tool_type: web
tags: [python, async, websockets, networking, web-server]
related_frameworks: [flask, fastapi, starlette]
features:
  - "Non-blocking server and HTTP client"
  - "WebSocket and long-polling support"
  - "Integrates with asyncio"
  - "Used inside Jupyter"
install:
  pip: "pip install tornado"
---

Tornado was ahead of its time when it appeared, offering non-blocking I/O in Python years before asyncio. It handled thousands of open connections on one process, which suited real-time feeds.

Most new projects choose FastAPI or Starlette today, but Tornado remains in production at many companies and underlies Jupyter's server. It is stable and rarely surprising.
