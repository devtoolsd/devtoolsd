---
name: Official MCP Servers
slug: mcp-servers
rank: 76
website: https://github.com/modelcontextprotocol/servers
description: The reference collection of MCP servers maintained by the protocol's steering group, covering files, Git, fetch, memory, and more.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: modelcontextprotocol/servers
logo: https://github.com/modelcontextprotocol.png?size=96
categories: [mcp]

tags: [mcp, servers, reference, filesystem, git]
platforms: [macos, linux, windows]
features:
  - Reference servers for filesystem, Git, fetch, memory, and time
  - Examples of how to build servers with the TypeScript and Python SDKs
  - Pointers to a large directory of community and vendor servers
install: |
  npx -y @modelcontextprotocol/server-filesystem ~/projects
---

This repository is where you start if you want to see what a well-formed MCP server looks like. It holds a handful of reference implementations for common jobs like reading local files, working with Git, fetching web pages, and storing simple memory, and each is small enough to read in one sitting.

Several earlier reference servers were moved out to the vendors who own the products, so the list is shorter than it once was, but it still works as a template for your own server. The README also links to the wider registry of community servers.

Treat these as examples rather than hardened production tools. If you need a database or a SaaS integration, check whether the vendor publishes an official server first, then evaluate community options with care.
