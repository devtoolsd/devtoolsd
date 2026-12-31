---
name: PeakProxy Network Inspector
slug: peakproxy-network-inspector
rank: 18
website: https://peakproxy.io/tools
description: A local Node.js utility for checking browser settings, HTTP headers, public IP addresses and DNS records.
tool_type: testing
pricing: free
open_source: true
license: MIT
github: PeakProxy/network-inspector
logo: https://github.com/PeakProxy.png?size=96
docs_url: https://github.com/PeakProxy/network-inspector#readme
categories: [networking]
tags: [http, dns, debugging, browser, nodejs]
platforms: [windows, macos, linux]
languages: [javascript]
language: javascript
features:
  - Inspect selected headers on a local HTTP request
  - Check browser language, time zone and display settings offline
  - Look up public IP addresses and DNS records on demand
install: |
  git clone https://github.com/PeakProxy/network-inspector.git
  cd network-inspector
  node server.mjs
company: PeakProxy
featured: false
---

Start the server with Node.js 22.16 or later and open the loopback address it prints. The browser check works offline. You can compare the language and time zone a page sees with the headers your browser sends to the local server. No account or package installation is required.

This is useful when a site keeps showing the wrong regional settings. The public IP check uses the Node.js connection, so a proxy configured only in the browser can produce a different result. Use the hosted browser check to compare those paths. The optional IP and DNS lookups contact external services, so keep internal hostnames out of the lookup field.
