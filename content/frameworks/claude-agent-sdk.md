---
name: Claude Agent SDK
slug: claude-agent-sdk
rank: 80
language: python
description: Anthropic's SDK for building agents on the same harness that powers Claude Code, with tools, permissions, subagents, and MCP.
logo: https://github.com/anthropics.png?size=96
website: https://code.claude.com/docs/en/agent-sdk/overview
github: anthropics/claude-agent-sdk-python
year: 2025
pricing: free
open_source: true
tool_type: ai
tags: [ai, agents, anthropic, claude-code, mcp, subagents]
related_frameworks: [openai-agents-sdk, langgraph, google-adk, pydantic-ai]
features:
  - "The agent loop, tools, and context management from Claude Code"
  - "Built-in tools for files, shell, search, and web"
  - "Subagents, hooks, and fine-grained permissions"
  - "MCP servers and custom tools"
  - "Python and TypeScript SDKs"
install:
  pip: "pip install claude-agent-sdk"
  npm: "npm install @anthropic-ai/claude-agent-sdk"
---

The Claude Agent SDK hands you the engine behind Claude Code as a library. Instead of writing your own loop for planning, calling tools, and managing a context window, you start a session, give it a set of tools and permissions, and stream back messages. The SDK began life as the Claude Code SDK and was renamed once it became clear people were building agents of every kind with it, not only coding ones.

It ships with practical tools for reading and editing files, running shell commands, searching, and fetching web pages, and you add your own through MCP or in-process functions. Hooks let you intercept actions, subagents handle parallel or delegated work, and the permission system controls what the agent may do.

It is tied to Claude models, which makes it simpler than provider-neutral frameworks and less flexible. Choose it when you want a coding-grade agent loop without writing one.
