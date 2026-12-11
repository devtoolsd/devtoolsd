---
name: jsdom
slug: jsdom
rank: 58
language: javascript
description: Pure-JavaScript implementation of the DOM and many web standards for Node.js, used for testing and server-side processing.
logo: https://github.com/jsdom.png?size=96
website: https://github.com/jsdom/jsdom
github: jsdom/jsdom
year: 2011
pricing: free
open_source: true
license: MIT
library_type: testing
tags: [dom, testing, nodejs, browser-environment, html]
frameworks: [react]
related_libraries: [cheerio]
---

jsdom emulates a browser environment in Node closely enough for component tests to run without opening Chrome. Jest uses it by default, and Vitest can too.

It is not a real browser, so layout and some APIs are missing. Happy-dom is faster but less complete, and real-browser testing with Playwright is the gold standard for fidelity.
