---
name: Tavily
slug: tavily
rank: 38
website: https://www.tavily.com
description: Search and extraction API designed for LLM agents, returning concise, citable results through a simple API and MCP server.
tool_type: api
pricing: freemium
open_source: false
docs_url: https://docs.tavily.com
categories: [agent-tools, api-tools]
tags: [search, api, agents, rag, mcp]
platforms: [web]
company: Tavily
features:
  - Search API tuned for agent use
  - Page extraction and crawling endpoints
  - Free monthly credits
  - Integrations with LangChain, LlamaIndex, and MCP
---

Tavily wraps web search and page extraction into one API with output shaped for LLMs: short snippets, relevance scores, and source URLs. LangChain and LlamaIndex agents often include it as their default web tool.

It offers a free tier for experimenting. As with any search tool for agents, treat retrieved text as untrusted, since web pages can carry prompt injection.
