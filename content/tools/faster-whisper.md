---
name: faster-whisper
slug: faster-whisper
rank: 44
website: https://github.com/SYSTRAN/faster-whisper
description: Reimplementation of Whisper using CTranslate2 that runs several times faster with lower memory use.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: SYSTRAN/faster-whisper
logo: https://github.com/SYSTRAN.png?size=96
categories: [ai-models, llm-runtimes]
tags: [speech-to-text, whisper, ctranslate2, performance, python]
platforms: [linux, macos, windows]
company: SYSTRAN
languages: [python]
language: python
features:
  - Same Whisper models with faster decoding
  - 8-bit quantization for CPU and GPU
  - Batched transcription and word timestamps
  - No dependency on PyTorch
install: |
  pip install faster-whisper
---

faster-whisper converts the Whisper weights to the CTranslate2 format, which gives faster inference and lower memory for the same accuracy. Many transcription apps and servers use it under the hood.

It is a library rather than an end-user app, so you write a few lines of Python to use it. Pair it with a voice activity detector to avoid transcribing silence.
