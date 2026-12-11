---
name: Falcon
slug: falcon
rank: 34
language: python
description: Minimalist Python framework for building fast REST APIs and microservices, with WSGI and ASGI support and a focus on reliability.
logo: https://github.com/falconry.png?size=96
website: https://falconframework.org
github: falconry/falcon
year: 2012
pricing: free
open_source: true
license: Apache-2.0
tool_type: web
tags: [python, api, rest, microservices, minimal]
related_frameworks: [flask, fastapi]
features:
  - "Resource classes with responder methods"
  - "WSGI and ASGI applications"
  - "Small dependency footprint"
  - "Strong performance for its size"
install:
  pip: "pip install falcon"
---

Falcon organizes an API as resources with methods named after HTTP verbs. It is lean, with few abstractions between your code and the request, so it is easy to profile and reason about.

It lacks the automatic documentation and validation of FastAPI, and you add those yourself. It remains used in infrastructure companies where explicit control and low overhead matter.
