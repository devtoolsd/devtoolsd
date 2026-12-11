---
name: Google ADK
slug: google-adk
rank: 64
language: python
description: Google's open-source Agent Development Kit for building, evaluating, and deploying agents and multi-agent systems.
logo: https://github.com/google.png?size=96
website: https://adk.dev
github: google/adk-python
year: 2025
pricing: free
open_source: true
license: Apache-2.0
tool_type: ai
tags: [ai, agents, google, gemini, multi-agent, vertex-ai]
related_frameworks: [openai-agents-sdk, langgraph, claude-agent-sdk, strands-agents]
features:
  - "Code-first agent definitions with tools and sub-agents"
  - "Workflow agents for sequential, parallel, and loop patterns"
  - "Built-in evaluation and a local dev UI"
  - "Deployment to Cloud Run and Vertex AI Agent Engine"
  - "Python, Java, Go, and TypeScript versions"
install:
  pip: "pip install google-adk"
---

Agent Development Kit, or ADK, is Google's framework for building agents in code. You define an agent with a model, instructions, and tools, compose several into a hierarchy, and run them with a local web UI for debugging. Workflow agents give you deterministic sequential, parallel, and loop structures when you do not want the model to decide the control flow.

It is optimized for Gemini and Google Cloud, with straightforward deployment to Cloud Run and Vertex AI, but works with other models through LiteLLM. It supports MCP and the Agent2Agent protocol, which Google also started.

If your team already runs on Google Cloud, ADK is the natural choice and includes evaluation tooling that others lack. Outside that ecosystem, framework-neutral alternatives may feel less tied to a single vendor.
