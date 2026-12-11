---
name: ONNX Runtime
slug: onnx-runtime
rank: 62
website: https://onnxruntime.ai
description: Cross-platform engine for running machine learning models in the ONNX format, from servers to browsers and phones.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: microsoft/onnxruntime
logo: https://github.com/microsoft.png?size=96
docs_url: https://onnxruntime.ai/docs
categories: [llm-runtimes, ml-frameworks]

tags: [inference, onnx, cross-platform, edge, microsoft]
platforms: [windows, macos, linux, web]
company: Microsoft
languages: [cpp]
language: cpp
features:
  - Runs models exported from PyTorch, TensorFlow, and scikit-learn
  - Hardware acceleration through CUDA, DirectML, CoreML, and others
  - APIs for Python, C#, C++, Java, JavaScript, and more
  - ONNX Runtime Web for in-browser inference
install: |
  pip install onnxruntime
---

ONNX Runtime takes a trained model exported to the ONNX format and runs it efficiently on whatever hardware you have. The same model file can execute on a server GPU, a Windows laptop's NPU, an Android phone, or in a web browser through WebAssembly or WebGPU. Microsoft uses it widely in its own products.

Its strength is portability. You train in PyTorch, export once, and deploy through bindings in the language your application already uses, whether that is C#, Java, or JavaScript. Execution providers hand work to accelerators like CUDA or DirectML.

For large language models, other engines such as vLLM and llama.cpp get more attention, but ONNX Runtime remains common for vision, speech, embedding, and smaller models shipped inside desktop and mobile apps.
