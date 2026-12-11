---
name: Cloudflare Agents SDK
slug: cloudflare-agents
rank: 46
website: https://developers.cloudflare.com/agents
description: Framework for building and deploying stateful AI agents on Cloudflare Workers and Durable Objects, with scheduling and WebSocket support.
tool_type: ai
pricing: freemium
open_source: true
license: MIT
github: cloudflare/agents
logo: https://github.com/cloudflare.png?size=96
docs_url: https://developers.cloudflare.com/agents
categories: [agent-tools, cloud-platforms]
tags: [agents, cloudflare, workers, durable-objects, typescript]
platforms: [web]
company: Cloudflare
languages: [typescript]
language: typescript
features:
  - Each agent is a Durable Object with its own state and storage
  - Built-in scheduling, WebSockets, and email handling
  - MCP server and client support
  - Deploys to Workers with one command
install: |
  npm create cloudflare@latest -- --template cloudflare/agents-starter
---

The Agents SDK maps an agent onto a Durable Object, which gives it a name, persistent storage, and a place to run for as long as it needs. You can schedule work, hold a WebSocket open to a browser, and call models or MCP servers, all inside Cloudflare's network.

It is attractive if you already use Workers because there are no servers to manage. It also ties you to Cloudflare's platform and its limits, so consider portability.
