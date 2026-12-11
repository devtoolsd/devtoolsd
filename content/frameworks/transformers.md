---
name: Transformers
slug: transformers
rank: 95
language: python
description: Hugging Face's library of pretrained models for text, vision, audio, and multimodal tasks, with one API across PyTorch, TensorFlow, and JAX.
logo: https://github.com/huggingface.png?size=96
website: https://huggingface.co/docs/transformers
github: huggingface/transformers
year: 2018
pricing: free
open_source: true
license: Apache-2.0
tool_type: ai
tags: [ai, nlp, llm, pretrained, pytorch, huggingface]
related_frameworks: [pytorch, tensorflow, jax, diffusers]
features:
  - "Hundreds of thousands of pretrained checkpoints on the Hub"
  - "pipeline API for inference in a few lines"
  - "Trainer and tooling for fine-tuning"
  - "Model definitions that other libraries and engines reuse"
install:
  pip: "pip install transformers torch"
---

Transformers is the common language of open-weight models. When a lab releases a new architecture, its reference implementation usually lands here, and the weights load with one call. Tokenizers, configs, and generation utilities come along, so you can go from a model name to output in a few lines.

Its pipeline API is the friendliest way to try a task, whether that is sentiment analysis, speech recognition, or image classification. For heavier work, the Trainer class and integrations with PEFT and TRL cover fine-tuning.

It is not the fastest way to serve a model, so production inference often moves to vLLM, llama.cpp, or ONNX Runtime, but those tools tend to read the same checkpoints. Learn Transformers once and most of the open-model world becomes accessible.

## Quick start

```python
from transformers import pipeline

classifier = pipeline("sentiment-analysis")
print(classifier("This library saves me hours every week."))
```
