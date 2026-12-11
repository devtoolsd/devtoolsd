---
name: Gemma
slug: gemma
rank: 58
website: https://deepmind.google/models/gemma/
description: Google's lightweight open-weight models built from the same research as Gemini, sized to run on laptops, phones, and single GPUs.
tool_type: ai
pricing: free
open_source: false
github: google-deepmind/gemma
logo: https://github.com/google-deepmind.png?size=96
docs_url: https://ai.google.dev/gemma/docs
categories: [ai-models]

tags: [llm, google, open-weights, small-models, on-device]
platforms: [web]
company: Google
features:
  - Small and mid-sized models for local and on-device use
  - Multimodal variants that accept images
  - Permissive terms that allow commercial use
  - Supported in Ollama, llama.cpp, vLLM, and mobile runtimes
---

Gemma is Google's answer to the question of what to give developers who want a capable model on modest hardware. The sizes run from small enough for a phone to large enough to need a good GPU, and recent versions accept images as well as text.

The license is a custom one with use restrictions rather than a standard open source license, though it allows commercial use. Gemma works with the usual tooling, so you can pull it into Ollama, run it with llama.cpp, or fine-tune it with Unsloth.

It is a sensible choice for on-device features and for experiments where running your own model matters more than topping a leaderboard. For heavier work, larger open models from Qwen and DeepSeek often have the edge.
