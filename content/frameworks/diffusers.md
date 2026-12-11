---
name: Diffusers
slug: diffusers
rank: 62
language: python
description: Hugging Face library for diffusion models that generate images, video, and audio, with ready-made pipelines and training tools.
logo: https://github.com/huggingface.png?size=96
website: https://huggingface.co/docs/diffusers
github: huggingface/diffusers
year: 2022
pricing: free
open_source: true
license: Apache-2.0
tool_type: ai
tags: [ai, diffusion, image-generation, huggingface, pytorch]
related_frameworks: [transformers, pytorch]
features:
  - "Pipelines for Stable Diffusion, FLUX, and many other models"
  - "Interchangeable schedulers and model components"
  - "Training and fine-tuning scripts including LoRA"
  - "Memory optimizations for consumer GPUs"
install:
  pip: "pip install diffusers transformers accelerate"
---

Diffusers is where open image generation models live in the Python world. A pipeline object wraps the text encoder, the denoising network, and the scheduler, so generating a picture is a few lines. Because the parts are separate, you can swap schedulers or add adapters like LoRA and ControlNet without rewriting everything.

It also includes training scripts and utilities for squeezing models onto smaller GPUs. Support has widened from images to video and audio models.

If you want a graphical interface instead of code, tools like ComfyUI sit on top of similar ideas. For developers building image features into applications, Diffusers is the standard library to learn.
