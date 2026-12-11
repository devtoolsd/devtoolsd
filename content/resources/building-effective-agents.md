---
name: Building Effective Agents
slug: building-effective-agents
rank: 78
website: https://www.anthropic.com/engineering/building-effective-agents
tool_type: guide
description: Anthropic's engineering article on agent design, distinguishing workflows from agents and recommending simple, composable patterns.
free: true
tags: [agents, llm, patterns, workflows, anthropic]
---

This influential post separates workflows, where code orchestrates LLM calls along predefined paths, from agents, where the model directs its own process. It describes patterns such as prompt chaining, routing, parallelization, orchestrator-workers, and evaluator-optimizer.

Its main advice is to start with the simplest solution and add complexity only when it measurably helps, and to invest in the tools the model uses.

It shaped how many teams approach agent projects and is a good companion to the frameworks in this directory. The details of models change, but the design guidance holds up well.
