---
name: LangGraph
slug: langgraph
rank: 84
language: python
description: Low-level framework for building stateful, long-running agents as graphs of nodes, with persistence and human-in-the-loop control.
logo: https://github.com/langchain-ai.png?size=96
website: https://www.langchain.com/langgraph
github: langchain-ai/langgraph
year: 2024
pricing: free
open_source: true
license: MIT
tool_type: ai
tags: [ai, agents, orchestration, workflows, python, langchain]
related_frameworks: [langchain, crewai, llama-index, pydantic-ai]
features:
  - "State graphs with nodes, edges, and conditional routing"
  - "Checkpointing so runs can pause, resume, and replay"
  - "Human-in-the-loop interrupts for approvals and edits"
  - "Streaming of tokens and intermediate steps"
  - "Python and JavaScript versions, plus LangGraph Platform for deployment"
install:
  pip: "pip install langgraph"
---

LangGraph models an agent as a graph. Each node is a function that reads and updates shared state, and edges decide what runs next, including loops and branches. That sounds like ceremony until you have written an agent that needs to retry a step, wait for a person, or run three tools in parallel. A plain while loop gets ugly fast, and the graph keeps the control flow visible.

Its best features are operational. Checkpointers save state after every step, so a long job can survive a crash, be paused for approval, or be rewound to try a different path. Streaming and tracing integrate with LangSmith.

It is more verbose than higher-level libraries like CrewAI or the OpenAI Agents SDK, and you will write more code to get a simple agent running. Pick it when the workflow is complicated enough that you want explicit control, and skip it when a single tool-calling loop does the job.
