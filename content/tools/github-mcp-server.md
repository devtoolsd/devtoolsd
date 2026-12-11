---
name: GitHub MCP Server
slug: github-mcp-server
rank: 72
website: https://github.com/github/github-mcp-server
description: GitHub's official MCP server for reading and changing repositories, issues, pull requests, and Actions from an AI agent.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: github/github-mcp-server
logo: https://github.com/github.png?size=96
docs_url: https://docs.github.com/en/copilot/how-tos/provide-context/use-mcp
categories: [mcp, version-control]

tags: [mcp, github, issues, pull-requests, actions]
platforms: [macos, linux, windows]
company: GitHub
languages: [go]
language: go
features:
  - Tools for repositories, issues, pull requests, and workflow runs
  - Toolsets you can turn on and off to limit what the agent sees
  - Hosted remote endpoint and a local binary
  - Read-only mode for safer exploration
install: |
  docker run -i --rm -e GITHUB_PERSONAL_ACCESS_TOKEN ghcr.io/github/github-mcp-server
---

The GitHub MCP server lets an agent do what you would normally do in the web UI: search code, read issues, open a pull request, check a failed workflow run. It is the official server, maintained by GitHub, and it runs either as a hosted service or as a local Go binary.

The toolset flags are the most practical feature. Exposing every tool consumes context and invites mistakes, so you can limit the agent to just issues, or just pull requests, and use read-only mode when you want it to look without touching.

Authentication uses a personal access token or OAuth, and the token's scopes define what the agent can do. Give it the least access that gets the job done.
