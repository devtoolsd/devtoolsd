---
name: Hugging Face
slug: hugging-face
rank: 92
website: https://huggingface.co
description: The hub for open models, datasets, and demo apps, plus the libraries and inference services around them.
tool_type: ai
pricing: freemium
open_source: false
github: huggingface/transformers
logo: https://github.com/huggingface.png?size=96
docs_url: https://huggingface.co/docs
categories: [llm-platforms, ml-frameworks]

tags: [models, datasets, spaces, hub, transformers, open-weights]
platforms: [web]
company: Hugging Face
features:
  - Hub hosting millions of models and datasets with git-based versioning
  - Spaces for running Gradio and Streamlit demos
  - Libraries including Transformers, Datasets, Diffusers, and Tokenizers
  - Inference Providers and dedicated Inference Endpoints
  - Model cards, leaderboards, and community discussions
---

Hugging Face is GitHub for machine learning. Researchers and companies publish model weights and datasets there, each with a model card, version history, and discussion thread. If a lab releases an open model, you will almost always find it on the Hub first, and tools like Ollama, LM Studio, and vLLM pull from it.

Around the hub sits a set of libraries that most ML developers use at some point: Transformers for loading and running models, Datasets for data, Diffusers for image generation, and Tokenizers. Spaces let anyone host a small demo app, which is how a lot of research gets shared.

The hub is free for public use, with paid tiers for private storage, compute, and enterprise controls. Quality is uneven, because anyone can upload, so check licenses, model cards, and download counts before depending on a model. Be careful with pickled weights from unknown authors, and prefer safetensors files.
