---
name: Agno
slug: agno
rank: 46
language: python
description: Python framework for building multi-modal agents and teams with memory, knowledge, and a ready-made runtime, formerly Phidata.
logo: https://github.com/agno-agi.png?size=96
website: https://www.agno.com
github: agno-agi/agno
year: 2022
pricing: freemium
open_source: true
license: Apache-2.0
tool_type: ai
tags: [ai, agents, multi-agent, memory, python, phidata]
related_frameworks: [crewai, langgraph, pydantic-ai]
features:
  - "Agents with tools, memory, and knowledge bases"
  - "Teams of agents with coordination modes"
  - "Multi-modal inputs including images, audio, and video"
  - "AgentOS runtime with a FastAPI app and control plane"
install:
  pip: "pip install agno"
---

Agno is the new name for Phidata, one of the early lightweight agent libraries. It focuses on making a capable agent from a short script: pick a model, attach tools and a knowledge base, switch on memory, and run it. Teams of agents can coordinate by routing, collaborating, or delegating.

The AgentOS runtime wraps your agents in a FastAPI service with a web UI, which is helpful for getting a prototype in front of other people quickly.

The agent framework space is crowded, and Agno competes mostly on speed of setup and a friendly API. It suits solo developers and small teams building practical assistants. Larger organizations tend to gravitate toward the frameworks backed by cloud vendors.
