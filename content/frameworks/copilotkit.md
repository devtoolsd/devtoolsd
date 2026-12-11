---
name: CopilotKit
slug: copilotkit
rank: 44
language: typescript
description: Open-source framework for building in-app AI copilots and agentic user interfaces in React, with the AG-UI protocol for connecting agents to the front end.
logo: https://github.com/CopilotKit.png?size=96
website: https://www.copilotkit.ai
github: CopilotKit/CopilotKit
year: 2023
pricing: freemium
open_source: true
license: MIT
tool_type: ai
tags: [copilots, react, agents, ui, ag-ui]
related_frameworks: [vercel-ai-sdk, langgraph, react]
features:
  - "Chat and sidebar components for React"
  - "Shared state between your app and an agent"
  - "AG-UI protocol for streaming agent events"
  - "Works with LangGraph, CrewAI, and others"
install:
  npm: "npm install @copilotkit/react-core @copilotkit/react-ui"
---

CopilotKit helps you put an assistant inside your product, not in a separate chat page. The assistant can see application state, call functions in your app, and render custom interface elements as it works.

Its AG-UI protocol standardizes how agent frameworks stream events to a UI. It is useful if your application already has a React front end and you want a coherent way to integrate agents.
