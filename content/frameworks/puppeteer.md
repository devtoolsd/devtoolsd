---
name: Puppeteer
slug: puppeteer
rank: 70
language: javascript
description: Node library from the Chrome team that controls Chrome and Firefox over DevTools or WebDriver BiDi, used for scraping, PDFs, and tests.
logo: https://github.com/puppeteer.png?size=96
website: https://pptr.dev
github: puppeteer/puppeteer
year: 2017
pricing: free
open_source: true
license: Apache-2.0
tool_type: testing
tags: [browser-automation, chrome, scraping, pdf, headless]
related_frameworks: [playwright, selenium, cypress]
features:
  - "High-level API over the Chrome DevTools Protocol"
  - "Headless by default, with a headed mode for debugging"
  - "Screenshots, PDFs, and network interception"
  - "Firefox support through WebDriver BiDi"
install:
  npm: "npm install puppeteer"
---

Puppeteer lets Node.js code drive a browser: open a page, wait for content, click, type, take a screenshot, or print a PDF. It was created by the Chrome team in 2017 and downloads a matching Chrome so it works right after installation.

It is widely used for scraping pages that need JavaScript, generating PDFs and social images, and quick end-to-end checks. Many serverless "screenshot" services run on it.

Playwright was started by several of the same engineers and has overtaken it for testing, with multi-browser support and a richer test runner. Puppeteer remains a good fit for scripting tasks in Chrome where you do not need a full test framework.
