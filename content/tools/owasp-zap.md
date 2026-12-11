---
name: OWASP ZAP
slug: owasp-zap
rank: 54
website: https://www.zaproxy.org
description: Free open-source web application security scanner that finds vulnerabilities through proxying and automated attacks.
tool_type: security
pricing: free
open_source: true
license: Apache-2.0
github: zaproxy/zaproxy
logo: https://github.com/zaproxy.png?size=96
docs_url: https://www.zaproxy.org/docs
categories: [security, testing]

tags: [dast, penetration-testing, owasp, scanner, proxy]
platforms: [windows, macos, linux]
languages: [java]
language: java
features:
  - Intercepting proxy for manual testing
  - Active and passive scanning
  - Automation framework and Docker images for CI
  - Add-ons marketplace
install: |
  brew install --cask zap
---

ZAP, the Zed Attack Proxy, is one of the most used free tools for testing web applications. You run it as an intercepting proxy, browse your app, and it passively flags issues such as missing security headers. Active scans then probe for problems like injection and cross-site scripting.

Its automation framework and Docker images make it practical to run baseline scans in CI against a staging environment.

Only test systems you own or have written permission to test, since active scans send attack traffic. Automated scanners find common problems, not logic flaws, so they complement manual review. Burp Suite is the main commercial alternative.
