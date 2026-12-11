---
name: ONNX
slug: onnx
rank: 50
language: python
description: Open standard format for representing machine learning models, which lets you move models between frameworks and run them on many runtimes.
logo: https://github.com/onnx.png?size=96
website: https://onnx.ai
github: onnx/onnx
year: 2017
pricing: free
open_source: true
license: Apache-2.0
tool_type: ai
tags: [model-format, interoperability, inference, pytorch, linux-foundation]
related_frameworks: [pytorch, tensorflow, scikit-learn]
features:
  - "Common operator set and file format"
  - "Exporters from PyTorch, TensorFlow, and scikit-learn"
  - "Runs on ONNX Runtime and other engines"
  - "Linux Foundation project"
install:
  pip: "pip install onnx"
---

ONNX describes a trained model as a graph of operators, which different frameworks can produce and runtimes can execute. Export from PyTorch, then run the model on a phone, in a browser, or in a C# service.

Not every operation or dynamic model converts cleanly, so test outputs against the original. For language models, most deployment now uses other formats, but ONNX is still strong for vision and classic ML.
