---
name: Reflex
slug: reflex
rank: 40
language: python
description: Framework for building full-stack web apps entirely in Python, compiling the interface to React and running logic on a Python backend.
logo: https://github.com/reflex-dev.png?size=96
website: https://reflex.dev
github: reflex-dev/reflex
year: 2022
pricing: freemium
open_source: true
license: Apache-2.0
tool_type: web
tags: [python, fullstack, react, ui, web]
related_frameworks: [streamlit, nicegui, fastapi]
features:
  - "UI components written as Python functions"
  - "State and event handlers in Python"
  - "Compiles to a React front end"
  - "Reflex Cloud for hosting"
install:
  pip: "pip install reflex"
---

Reflex, formerly Pynecone, is for Python developers who want a full web app without learning JavaScript. You define components and state in Python, and the framework builds a React front end that talks to a FastAPI-style backend.

It supports richer apps than Streamlit, with routing and authentication. The abstraction can be limiting when you need custom front-end behavior, and the ecosystem is much smaller than React's.
