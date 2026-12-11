---
name: Gradio
slug: gradio
rank: 74
language: python
description: Build web interfaces for machine learning models in a few lines of Python, with sharing links and Hugging Face Spaces hosting.
logo: https://github.com/gradio-app.png?size=96
website: https://www.gradio.app
github: gradio-app/gradio
year: 2019
pricing: free
open_source: true
license: Apache-2.0
tool_type: data
tags: [python, ml, demos, ui, huggingface]
related_frameworks: [streamlit, transformers, fastapi]
features:
  - "Interface class wraps a function with inputs and outputs"
  - "Blocks API for custom layouts"
  - "Temporary public share links"
  - "Automatic API endpoints and client libraries"
  - "Native hosting on Hugging Face Spaces"
install:
  pip: "pip install gradio"
---

Gradio wraps a Python function in a web interface. Declare the input type, the output type, and call launch, and you get a page with upload widgets, text boxes, and a results panel. A flag generates a temporary public link, which is how a lot of research demos get shared.

It underpins many Hugging Face Spaces, and every Gradio app also exposes an API with Python and JavaScript clients. The Blocks API allows full custom layouts when the simple Interface class is not enough.

Streamlit overlaps with it, and the usual split is that Gradio fits model demos with clear inputs and outputs, while Streamlit suits dashboards and multi-page tools. Neither is meant for large production applications.

## Quick start

```python
import gradio as gr

def greet(name):
    return f"Hello, {name}!"

gr.Interface(fn=greet, inputs="text", outputs="text").launch()
```
