---
name: Strands Agents
slug: strands-agents
rank: 56
language: python
description: AWS's open-source SDK for building agents with a model-driven approach, supporting many providers and deployment on Bedrock AgentCore.
logo: https://github.com/strands-agents.png?size=96
website: https://strandsagents.com
github: strands-agents/harness-sdk
year: 2025
pricing: free
open_source: true
license: Apache-2.0
tool_type: ai
tags: [ai, agents, aws, bedrock, mcp, python]
related_frameworks: [google-adk, openai-agents-sdk, langgraph]
features:
  - "Agent loop driven by the model with a short prompt and tool list"
  - "Works with Amazon Bedrock, Anthropic, OpenAI, Ollama, and others"
  - "MCP and A2A support"
  - "OpenTelemetry tracing"
  - "Python and TypeScript SDKs"
install:
  pip: "pip install strands-agents"
---

Strands takes the view that modern models can plan for themselves, so the framework should mostly stay out of the way. You give an agent a prompt and a list of tools, and the model decides what to call and when. A basic agent is a few lines of code, and the toolkit adds multi-agent patterns when you need them.

AWS built it for its own products and open-sourced it in 2025. It runs against Bedrock by default but also supports Anthropic, OpenAI, Ollama, and other providers, and it ties into Bedrock AgentCore for hosting.

It is not tied to AWS in a strict sense, though the best deployment story is there. If your stack lives in AWS, it deserves a look. Otherwise the choice between it and its peers comes down to style and ecosystem.
