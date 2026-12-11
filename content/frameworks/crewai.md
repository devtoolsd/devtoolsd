---
name: CrewAI
slug: crewai
rank: 74
language: python
description: Framework for orchestrating teams of role-playing AI agents that collaborate on tasks, independent of LangChain.
logo: https://github.com/crewAIInc.png?size=96
website: https://www.crewai.com
github: crewAIInc/crewAI
year: 2023
pricing: freemium
open_source: true
license: MIT
tool_type: ai
tags: [ai, agents, multi-agent, orchestration, python]
related_frameworks: [langgraph, autogen, openai-agents-sdk, agno]
features:
  - "Agents defined by role, goal, and backstory"
  - "Tasks and crews that run sequentially or hierarchically"
  - "Flows for event-driven control over multi-step processes"
  - "Tool use and MCP support"
  - "CrewAI AMP platform for deployment and monitoring"
install:
  pip: "pip install crewai"
---

CrewAI frames multi-agent work as a team. You define agents with a role, a goal, and a backstory, assign them tasks, and put them in a crew that runs the tasks in order or under a manager agent. The metaphor is easy to explain to non-engineers, which is a big part of why it spread.

Flows add a more controllable layer on top, letting you wire crews and plain Python steps into an event-driven pipeline. It is a standalone library with its own agent loop, not a wrapper around LangChain.

Role-playing agents can burn a lot of tokens talking to each other, and many tasks are better served by a single capable agent with good tools. Use CrewAI when the team metaphor matches the problem, such as research, drafting, and review as separate stages.
