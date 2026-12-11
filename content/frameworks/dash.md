---
name: Dash
slug: dash
rank: 54
language: python
description: Python framework from Plotly for building analytical web apps with interactive charts, without writing JavaScript.
logo: https://github.com/plotly.png?size=96
website: https://dash.plotly.com
github: plotly/dash
year: 2015
pricing: freemium
open_source: true
license: MIT
tool_type: data
tags: [dashboards, plotly, python, data-apps, visualization]
related_frameworks: [streamlit, gradio, flask]
features:
  - "Layouts built from Python components"
  - "Callbacks connect inputs to outputs"
  - "Plotly charts with hover, zoom, and selection"
  - "Built on Flask and React"
install:
  pip: "pip install dash"
---

Dash lets a Python developer build an interactive dashboard from components and callbacks. You declare a layout with dropdowns and graphs, then write functions that update outputs when inputs change. Underneath, Flask serves the app and React renders it, but you rarely touch either.

It is strong for dashboards with rich Plotly charts, and many companies use it for internal analytics. Dash Enterprise, a paid product, adds deployment and authentication.

Compared with Streamlit, it is more explicit and more flexible for complex layouts, at the cost of more code. The callback model can become tangled in large apps. Choose it when you need precise control over interactivity.
