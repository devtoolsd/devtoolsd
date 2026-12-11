---
name: Genkit
slug: genkit
rank: 44
language: typescript
description: Open-source framework from Google and Firebase for building AI-powered apps in TypeScript, Go, and Python, with flows, tracing, and a local developer UI.
logo: https://github.com/genkit-ai.png?size=96
website: https://genkit.dev
github: genkit-ai/genkit
year: 2024
pricing: free
open_source: true
license: Apache-2.0
tool_type: ai
tags: [llm, firebase, flows, tracing, google]
related_frameworks: [vercel-ai-sdk, langgraph, google-adk]
features:
  - "Flows as testable, traceable functions"
  - "Plugins for Gemini, OpenAI, Anthropic, and Ollama"
  - "Developer UI for running and inspecting flows"
  - "Deploy to Cloud Run or Firebase"
install:
  npm: "npm install genkit"
---

Genkit structures AI features as flows, which are normal functions with typed input and output that get traced automatically. Its local UI lets you run a flow, see each model call, and compare prompts.

It works with several model providers, not just Google's. It is a good fit for Firebase and Google Cloud users who want structure without a heavy framework.
