---
name: Inspect
slug: inspect-ai
rank: 40
website: https://inspect.aisi.org.uk
description: Open-source framework for LLM evaluations from the UK AI Security Institute, with solvers, scorers, and agent sandboxes.
tool_type: testing
pricing: free
open_source: true
license: MIT
github: UKGovernmentBEIS/inspect_ai
logo: https://github.com/UKGovernmentBEIS.png?size=96
docs_url: https://inspect.aisi.org.uk
categories: [llm-observability, testing]

tags: [llm, evals, benchmarks, agents, safety, python]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Tasks composed from datasets, solvers, and scorers
  - Sandboxed tool use for agent evaluations
  - Log viewer and VS Code extension
  - Ready-made evals for coding, reasoning, and safety
install: |
  pip install inspect-ai
---

Inspect comes from the UK government's AI Security Institute and is used by researchers who run careful evaluations of frontier models. A task is built from a dataset, a solver that drives the model, and a scorer, with sandboxes for evaluating agents that run tools and code.

The built-in log viewer and VS Code extension make it pleasant to dig into individual samples. A collection of community-maintained evals covers coding, reasoning, and safety topics.

It is aimed at people running structured evaluations more than at app developers who want simple regression checks, for whom Promptfoo or DeepEval will feel lighter. For serious benchmarking work, it is among the cleanest codebases around.
