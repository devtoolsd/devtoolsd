---
name: NiceGUI
slug: nicegui
rank: 38
language: python
description: Python framework for creating web-based user interfaces with a simple API, built on FastAPI, Vue, and Quasar components.
logo: https://github.com/zauberzeug.png?size=96
website: https://nicegui.io
github: zauberzeug/nicegui
year: 2021
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [python, gui, fastapi, vue, dashboards]
related_frameworks: [streamlit, reflex, fastapi]
features:
  - "Widgets as Python objects with event handlers"
  - "Runs in the browser or as a native window"
  - "Integrates with FastAPI and Plotly"
  - "Auto-reload during development"
install:
  pip: "pip install nicegui"
---

NiceGUI lets you build interactive pages with Python only: `ui.button('Click', on_click=...)` and the browser updates in real time. Zauberzeug created it for robotics dashboards, and it works well for tools and control panels.

Unlike Streamlit, it does not rerun your script on each interaction, which makes state easier to reason about. It is a good fit for internal tools written by Python developers.
