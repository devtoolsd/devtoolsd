---
name: MCP Registry
slug: mcp-registry
rank: 36
website: https://registry.modelcontextprotocol.io
description: The official community registry where MCP servers are published and discovered, with a standard metadata format and an API.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: modelcontextprotocol/registry
logo: https://github.com/modelcontextprotocol.png?size=96
docs_url: https://github.com/modelcontextprotocol/registry
categories: [mcp]
tags: [mcp, registry, discovery, servers, metadata]
platforms: [web]
company: Agentic AI Foundation
languages: [go]
language: go
features:
  - Central catalog of MCP servers
  - server.json metadata describing packages and remotes
  - REST API for clients and aggregators
  - Namespace verification tied to GitHub or domains
---

With thousands of MCP servers scattered around the web, clients need a trustworthy way to find and install them. The MCP Registry gives servers a canonical entry with a name, description, and installation details, and exposes it through an API that other directories build on.

Publication does not mean a server has been audited. Verified namespaces help you know who published it, but you still need to read what a server does before connecting it to your tools.
