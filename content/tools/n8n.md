---
name: n8n
slug: n8n
rank: 76
website: https://n8n.io
description: Workflow automation platform with a visual editor, hundreds of integrations, and first-class AI agent nodes, self-hostable under a fair-code license.
tool_type: platform
pricing: freemium
open_source: false
license: Sustainable Use License
github: n8n-io/n8n
logo: https://github.com/n8n-io.png?size=96
docs_url: https://docs.n8n.io
categories: [workflow-automation, ai-app-builders]

tags: [automation, workflows, low-code, ai-agents, self-hosted]
platforms: [web]
languages: [typescript]
language: typescript
features:
  - Node-based visual workflow editor
  - Hundreds of integrations plus HTTP and code nodes
  - AI agent and LLM chain nodes with tool use
  - Self-host with Docker or use n8n Cloud
install: |
  npx n8n
---

n8n sits between no-code automation tools and real programming. You connect nodes on a canvas to move data between services, but you can drop into JavaScript or Python in any step when the visual blocks run out. That balance makes it a favorite with developers who got tired of Zapier's limits and pricing.

In the last two years it added AI agent nodes, so a workflow can include an LLM that calls tools, searches a vector store, and decides what to do next. Many teams use it to wire models into email, Slack, spreadsheets, and CRMs without writing a service.

The source is visible, but the Sustainable Use License forbids offering it as a competing hosted service, so it is "fair-code" rather than open source in the OSI sense. For internal automation, that rarely matters.
