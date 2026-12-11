---
name: Replicate
slug: replicate
rank: 50
website: https://replicate.com
description: Run open and fine-tuned models through a simple API, with pay-per-use pricing and a packaging tool called Cog.
tool_type: ai
pricing: paid
open_source: false
github: replicate/cog
logo: https://github.com/replicate.png?size=96
docs_url: https://replicate.com/docs
categories: [llm-platforms, ml-frameworks]

tags: [models, api, inference, image-generation, cog]
platforms: [web]
company: Replicate
features:
  - Hosted API for thousands of community models
  - Cog packages a model into a reproducible container
  - Pay only while a prediction runs
  - Fine-tuning for image and language models
---

Replicate hosts machine learning models behind a uniform API. Image generators, speech models, video tools, and language models are all a few lines of code away, and you pay for the seconds a prediction runs. It is popular for adding image or audio features to an app without managing GPUs.

Model authors package their work with Cog, an open-source tool that wraps a model and its dependencies in a container with a clean interface. That makes it easy to publish your own model and have it callable immediately.

Cold starts can add latency for less popular models, and costs rise with volume. It shines for prototypes and creative tools. Once you know your traffic, compare the bill with running your own inference stack.
