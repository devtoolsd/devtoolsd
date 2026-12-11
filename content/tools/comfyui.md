---
name: ComfyUI
slug: comfyui
rank: 56
website: https://www.comfy.org
description: Node-based interface and engine for building generative image, video, and audio workflows, with a huge community of custom nodes.
tool_type: ai
pricing: freemium
open_source: true
license: GPL-3.0
github: Comfy-Org/ComfyUI
docs_url: https://docs.comfy.org
categories: [ml-frameworks, ai-app-builders]
tags: [diffusion, image-generation, workflows, nodes, python]
platforms: [windows, macos, linux]
languages: [python]
language: python
features:
  - Visual graph of loaders, samplers, and post-processing nodes
  - Runs Stable Diffusion, FLUX, and many other models locally
  - Thousands of community custom nodes
  - API mode for running workflows from code
install: |
  git clone https://github.com/Comfy-Org/ComfyUI && cd ComfyUI && pip install -r requirements.txt
---

ComfyUI lets you see and change every step of an image generation pipeline. Instead of a prompt box, you connect nodes for the model, text encoders, samplers, upscalers, and control networks, and you can save the whole graph as a reusable workflow.

That power attracted a large community that shares workflows and nodes, and the engine can be driven through an API for production use. It has a learning curve, and installing many custom nodes can create dependency and security headaches, so use known sources.
