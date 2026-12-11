---
name: PEFT
slug: peft
rank: 56
language: python
description: Hugging Face library for parameter-efficient fine-tuning methods such as LoRA and QLoRA, which adapt large models by training small add-on weights.
logo: https://github.com/huggingface.png?size=96
website: https://huggingface.co/docs/peft
github: huggingface/peft
year: 2022
pricing: free
open_source: true
license: Apache-2.0
tool_type: ai
tags: [fine-tuning, lora, qlora, llm, huggingface]
related_frameworks: [transformers, trl, accelerate]
features:
  - "LoRA, adapters, prefix tuning, and more"
  - "Reduces trainable parameters by orders of magnitude"
  - "Merge adapters back into the base model"
  - "Integrates with Transformers and TRL"
install:
  pip: "pip install peft"
---

Fine-tuning a whole model needs a lot of memory. PEFT trains small adapter matrices instead, so a large model can be customized on one GPU, and the adapters are tiny files you can swap in and out.

LoRA has become the default method for open-model customization, and PEFT is the standard implementation. Evaluate results carefully, since adapters can still forget or overfit.
