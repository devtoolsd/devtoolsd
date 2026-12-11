---
name: Scrapy
slug: scrapy
rank: 64
language: python
description: Fast, high-level web crawling and scraping framework for Python, with spiders, pipelines, and middleware.
logo: https://github.com/scrapy.png?size=96
website: https://scrapy.org
github: scrapy/scrapy
year: 2008
pricing: free
open_source: true
license: BSD-3-Clause
tool_type: data
tags: [scraping, crawling, python, spiders, data-extraction]
related_frameworks: [pandas, celery]
features:
  - "Spiders define how to follow links and extract data"
  - "Asynchronous engine built on Twisted"
  - "Item pipelines, middlewares, and extensions"
  - "Built-in throttling, retries, and export to JSON or CSV"
install:
  pip: "pip install scrapy"
---

Scrapy is built for crawling many pages reliably. You write a spider that starts at some URLs, extracts fields with CSS or XPath selectors, and yields items and further requests. The engine handles concurrency, retries, politeness delays, and exporting results.

It scales from a one-off script to a long-running crawl across millions of pages, and an ecosystem of extensions covers proxies, browsers, and scheduling.

JavaScript-heavy sites need a browser plugin such as Playwright integration. Always respect robots.txt, terms of service, and rate limits, and consider whether an official API exists. Firecrawl and browser-based tools handle some modern use cases more easily.
