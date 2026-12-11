---
name: Label Studio
slug: label-studio
rank: 44
website: https://labelstud.io
description: Open-source data labeling tool for text, images, audio, and video, widely used to build training and evaluation datasets.
tool_type: ai
pricing: freemium
open_source: true
license: Apache-2.0
github: HumanSignal/label-studio
logo: https://github.com/HumanSignal.png?size=96
docs_url: https://labelstud.io/guide
categories: [ml-frameworks, data-engineering]
tags: [labeling, annotation, datasets, ml, evaluation]
platforms: [web, linux]
company: HumanSignal
languages: [python, typescript]
language: python
features:
  - Configurable labeling interfaces for many data types
  - Model-assisted pre-labeling
  - Export to common formats
  - Self-hosted community edition and a managed enterprise product
install: |
  pip install label-studio
---

Good models and good evaluations both start with labeled examples. Label Studio lets you define an annotation task with an XML-like config, import data, and have people, or a model, label it in a browser. It handles classification, bounding boxes, transcription, and ranking of model outputs.

For LLM work it is often used to collect human judgments on responses. Team features such as quality review live in the paid edition.
