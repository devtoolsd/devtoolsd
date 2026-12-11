---
name: Outlines
slug: outlines
rank: 44
language: python
description: Library for guaranteed structured generation from language models, constraining output to JSON schemas, regexes, or grammars during decoding.
logo: https://github.com/dottxt-ai.png?size=96
website: https://dottxt-ai.github.io/outlines
github: dottxt-ai/outlines
year: 2023
pricing: free
open_source: true
license: Apache-2.0
tool_type: ai
tags: [structured-output, llm, constrained-decoding, json, python]
related_frameworks: [transformers, pydantic-ai, dspy]
features:
  - "Constrain generation with JSON Schema or Pydantic"
  - "Regex and context-free grammar support"
  - "Works with transformers, vLLM, and llama.cpp"
  - "Applies constraints at the token level"
install:
  pip: "pip install outlines"
---

Instead of asking a model to produce JSON and retrying when it fails, Outlines restricts which tokens the model may choose at each step, so the output always matches the schema. That is especially valuable with small local models.

Hosted APIs now offer structured outputs, and this approach brings the same guarantee to open models. The ideas have been adopted by inference engines.
