---
name: spaCy
slug: spacy
rank: 68
language: python
description: Industrial-strength natural language processing library for Python with fast pipelines for tokenization, entities, parsing, and text classification.
logo: https://github.com/explosion.png?size=96
website: https://spacy.io
github: explosion/spaCy
year: 2015
pricing: free
open_source: true
license: MIT
tool_type: ai
tags: [nlp, python, ner, pipelines, text]
related_frameworks: [transformers, nltk]
features:
  - "Pretrained pipelines for many languages"
  - "Named entity recognition and dependency parsing"
  - "Custom training and rule-based matching"
  - "Integration with transformer models and LLMs"
install:
  pip: "pip install spacy"
---

spaCy is built for production text processing. A few lines load a pipeline and return tokens, entities, and grammatical structure, quickly and predictably, which is why it is common in data pipelines.

Large language models have replaced it for open-ended tasks, but for fast, cheap extraction at scale it remains valuable, and it can wrap LLM calls inside the same pipeline.
