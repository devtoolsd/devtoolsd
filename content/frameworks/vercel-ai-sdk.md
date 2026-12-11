---
name: Vercel AI SDK
slug: vercel-ai-sdk
rank: 86
language: typescript
description: TypeScript toolkit for building AI features with a unified model interface, streaming, tool calling, and React hooks.
logo: https://github.com/vercel.png?size=96
website: https://ai-sdk.dev
github: vercel/ai
year: 2023
pricing: free
open_source: true
license: Apache-2.0
tool_type: ai
tags: [ai, llm, typescript, streaming, react, nextjs]
related_frameworks: [mastra, langchain, nextjs, react]
features:
  - "One API across OpenAI, Anthropic, Google, and many other providers"
  - "generateText, streamText, and structured object generation"
  - "Tool calling and multi-step agent loops"
  - "UI hooks for React, Vue, Svelte, and Angular"
  - "Optional AI Gateway for routing and observability"
install:
  npm: "npm install ai"
---

The AI SDK is the most widely used way to add language models to a JavaScript application. You pick a provider package, call `generateText` or `streamText`, and swap providers by changing one line. Structured output with Zod schemas, tool calling, and multi-step loops are all in the box.

Its front-end hooks are what made it popular with Next.js teams. A `useChat` hook handles message state and streaming, so a chat interface takes minutes instead of days, and similar hooks exist for other UI frameworks.

It is deliberately a toolkit rather than a full agent platform, so memory, workflows, and evaluation need other libraries. Mastra builds on it for that reason. For most web apps that just need model calls with streaming, this is the starting point.
