---
name: Streamlit
slug: streamlit
rank: 80
language: python
description: Turn Python scripts into interactive web apps with a few lines of code, popular for data tools and AI demos.
logo: https://github.com/streamlit.png?size=96
website: https://streamlit.io
github: streamlit/streamlit
year: 2019
pricing: free
open_source: true
license: Apache-2.0
tool_type: data
tags: [python, dashboards, data-apps, ui, ai-demos]
related_frameworks: [gradio, fastapi]
features:
  - "Widgets such as sliders, text inputs, and file uploaders"
  - "Script reruns on every interaction"
  - "Built-in caching and session state"
  - "Chat components for LLM apps"
  - "Deploy to Streamlit Community Cloud"
install:
  pip: "pip install streamlit"
---

Streamlit lets a data scientist build a web app without learning HTML or JavaScript. You write a Python script, call functions like `st.slider` or `st.dataframe`, and run it with `streamlit run`. Each interaction reruns the script from the top, which is simple to reason about even if it surprises people at first.

It became the default for internal dashboards, model demos, and quick LLM chat interfaces, thanks to chat components and easy deployment to Community Cloud.

The rerun model makes complex, stateful apps clumsy, and you will fight it once you need fine control over layout or performance. For polished products, a real web framework wins. For getting something in front of colleagues by this afternoon, nothing beats it.

## Quick start

```python
import streamlit as st

name = st.text_input("Your name")
if name:
    st.write(f"Hello, {name}!")
```
