---
name: tiktoken
slug: tiktoken
rank: 52
language: python
description: Fast byte-pair encoding tokenizer from OpenAI that counts and encodes tokens for OpenAI models, written in Rust with Python bindings.
logo: https://github.com/openai.png?size=96
website: https://github.com/openai/tiktoken
github: openai/tiktoken
year: 2022
pricing: free
open_source: true
license: MIT
library_type: utility
tags: [tokenizer, llm, openai, bpe, rust]
frameworks: []
related_libraries: [openai-python]
---

Counting tokens helps you stay within context limits and estimate costs. tiktoken loads the same encodings OpenAI's models use and runs several times faster than pure Python alternatives.

Other providers use different tokenizers, so counts may not match. Use each provider's token counting endpoint for exact numbers.
