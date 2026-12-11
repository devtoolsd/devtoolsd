---
name: Crawl4AI
slug: crawl4ai
rank: 42
website: https://crawl4ai.com
description: Open-source web crawler built for LLMs that renders pages with a browser and returns clean Markdown and structured data.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: unclecode/crawl4ai
docs_url: https://docs.crawl4ai.com
categories: [agent-tools]
tags: [crawling, scraping, markdown, playwright, rag]
platforms: [linux, macos, windows]
languages: [python]
language: python
features:
  - Playwright-based rendering of dynamic pages
  - Markdown output with content filtering
  - Extraction with CSS selectors or LLM prompts
  - Async API and Docker image
install: |
  pip install crawl4ai
---

Crawl4AI is a self-hosted alternative to services such as Firecrawl. It drives a headless browser, strips boilerplate, and returns Markdown ready for chunking, with options to extract fields using selectors or a language model.

You run it yourself, so you manage browsers, proxies, and politeness. Respect robots.txt and site terms, and expect some sites to block automated traffic.
