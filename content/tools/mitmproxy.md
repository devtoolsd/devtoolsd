---
name: mitmproxy
slug: mitmproxy
rank: 62
website: https://mitmproxy.org
description: Interactive HTTPS proxy for intercepting, inspecting, and modifying traffic, with a terminal UI, web UI, and Python scripting.
tool_type: api
pricing: free
open_source: true
license: MIT
github: mitmproxy/mitmproxy
logo: https://github.com/mitmproxy.png?size=96
docs_url: https://docs.mitmproxy.org/stable
categories: [api-tools, security]

tags: [proxy, https, debugging, python, traffic]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Intercept and edit HTTP, HTTPS, and WebSocket traffic
  - Terminal interface and web interface
  - Python addons for scripting
  - Transparent and reverse proxy modes
install: |
  brew install mitmproxy
---

mitmproxy sits between a client and the network so you can watch every request, pause it, change it, and replay it. Install its certificate on a device, point the device at the proxy, and you see what a mobile app or a third-party script really sends. It is a staple for debugging APIs and for reverse engineering.

Its Python addon API lets you rewrite responses, record traffic for tests, or simulate failures. The `mitmweb` interface offers a friendlier view, and `mitmdump` suits scripts.

Use it only on traffic you are allowed to inspect. Certificate pinning in modern apps blocks interception unless you bypass it. For everyday web debugging, browser dev tools are easier, and Charles and Proxyman are polished paid alternatives.
