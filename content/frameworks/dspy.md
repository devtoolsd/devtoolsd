---
name: DSPy
slug: dspy
rank: 64
language: python
description: Stanford's framework for programming language models with declarative modules and automatic prompt optimization instead of hand-written prompts.
logo: https://github.com/stanfordnlp.png?size=96
website: https://dspy.ai
github: stanfordnlp/dspy
year: 2023
pricing: free
open_source: true
license: MIT
tool_type: ai
tags: [ai, prompt-optimization, llm, compilers, python, research]
related_frameworks: [langchain, llama-index, pydantic-ai]
features:
  - "Signatures that declare inputs and outputs of an LLM step"
  - "Modules like Predict, ChainOfThought, and ReAct"
  - "Optimizers that tune prompts and few-shot examples against a metric"
  - "Works with most model providers"
install:
  pip: "pip install dspy"
---

DSPy flips the usual workflow. Instead of tuning prompts by hand until a demo works, you declare what each step should take and return, write a metric that scores outputs, and let an optimizer search for better prompts and examples. The result is closer to training a model than editing a text file.

You build programs from modules like chain-of-thought or ReAct, then compile them against a small dataset. When you switch to a different model, you recompile instead of rewriting prompts, which is a real advantage when models change every few months.

The learning curve is real, because the abstractions differ from other frameworks and you need a metric and some examples before it pays off. Teams with measurable tasks and a stack of evaluation data get the most out of it.
