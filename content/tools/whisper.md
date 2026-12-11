---
name: Whisper
slug: whisper
rank: 60
website: https://github.com/openai/whisper
description: OpenAI's open-source speech recognition model that transcribes and translates audio in many languages.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: openai/whisper
logo: https://github.com/openai.png?size=96
categories: [ai-models]
tags: [speech-to-text, transcription, audio, multilingual, pytorch]
platforms: [macos, linux, windows]
company: OpenAI
languages: [python]
language: python
features:
  - Transcription in around a hundred languages
  - Translation into English
  - Several model sizes from tiny to large
  - Command-line tool and Python API
install: |
  pip install openai-whisper
---

Whisper made good speech recognition something you can run yourself. Feed it an audio file and it returns a transcript with timestamps, and smaller sizes run on a laptop. It is used inside many note-taking, subtitle, and voice assistant products.

It can hallucinate text during silence or noisy audio, so check important transcripts. Faster implementations such as faster-whisper and whisper.cpp reduce the cost of running it.
