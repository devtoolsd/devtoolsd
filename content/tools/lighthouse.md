---
name: Lighthouse
slug: lighthouse
rank: 66
website: https://developer.chrome.com/docs/lighthouse
description: Open-source auditing tool that scores web pages on performance, accessibility, SEO, and best practices, run from DevTools or the command line.
tool_type: testing
pricing: free
open_source: true
license: Apache-2.0
github: GoogleChrome/lighthouse
logo: https://github.com/GoogleChrome.png?size=96
docs_url: https://developer.chrome.com/docs/lighthouse/overview
categories: [testing, code-quality]
tags: [performance, accessibility, seo, web-vitals, audit]
platforms: [windows, macos, linux]
company: Google
languages: [javascript]
language: javascript
features:
  - Scores for performance, accessibility, SEO, and best practices
  - Core Web Vitals measurements
  - Runs in DevTools, CLI, or CI
  - Lighthouse CI for tracking regressions
install: |
  npm install -g lighthouse
---

Lighthouse loads a page in a controlled environment and reports how it performs. It highlights large images, render-blocking scripts, missing alt text, and layout shifts, with advice for each issue.

Lab scores differ from real user data, so combine it with field metrics from real traffic. Running Lighthouse CI on pull requests helps stop performance regressions from sneaking in.
