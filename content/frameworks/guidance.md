---
name: Guidance
slug: guidance
rank: 36
language: python
description: Programming paradigm from Microsoft for steering language models with constrained generation, interleaving control flow, and structured output.
logo: https://github.com/guidance-ai.png?size=96
website: https://github.com/guidance-ai/guidance
github: guidance-ai/guidance
year: 2022
pricing: free
open_source: true
license: MIT
tool_type: ai
tags: [constrained-decoding, llm, structured-output, python, prompting]
related_frameworks: [outlines, dspy, transformers]
features:
  - "Mix Python control flow with model generation"
  - "Select, regex, and grammar constraints"
  - "Works with local models and some APIs"
  - "Efficient token healing and caching"
install:
  pip: "pip install guidance"
---

Guidance lets you write a program where some parts are Python logic and others are model output, with constraints that force the model to follow a format. It can reduce the number of calls compared with multi-step prompting.

It is more of a research-oriented toolkit than a mainstream framework. It pairs well with local models where you control decoding.
