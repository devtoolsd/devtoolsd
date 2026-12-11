---
name: Firecrawl
slug: firecrawl
rank: 60
website: https://www.firecrawl.dev
description: API that crawls websites and turns them into clean Markdown or structured data for LLMs.
tool_type: ai
pricing: freemium
open_source: true
license: AGPL-3.0
github: firecrawl/firecrawl
logo: https://github.com/firecrawl.png?size=96
docs_url: https://docs.firecrawl.dev
categories: [agent-tools]

tags: [scraping, crawling, markdown, rag, api]
platforms: [web]
languages: [typescript]
language: typescript
features:
  - Scrape, crawl, and map endpoints
  - Returns Markdown, HTML, or JSON extracted with a schema
  - Handles JavaScript-rendered pages
  - MCP server and SDKs for Python and Node
  - Self-hostable core
install: |
  pip install firecrawl-py
---

Firecrawl solves the unglamorous problem of getting website content into a form a model can use. Give it a URL and it returns clean Markdown, handling JavaScript rendering and stripping navigation clutter. Crawl mode follows links across a whole site, and extraction mode pulls fields into a schema you define.

It is widely used for RAG pipelines, documentation ingestion, and giving agents a way to read the web. An MCP server lets coding agents call it directly.

The core is AGPL-3.0, so embedding it into a closed product has license implications, and the managed API is usage-priced. Check a site's terms and robots rules before crawling it at scale.
