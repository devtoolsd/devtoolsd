---
name: Requests
slug: requests
rank: 94
language: python
description: Simple, elegant HTTP library for Python, human-friendly API for GET, POST, sessions, authentication, and SSL.
website: https://requests.readthedocs.io
github: psf/requests
year: 2011
pricing: free
open_source: true
license: Apache-2.0
library_type: http
tags: [http, rest, api, python, networking]
frameworks: [django, flask, fastapi]
related_libraries: [httpx, pydantic]
---

Requests is the canonical Python HTTP library, its tagline "HTTP for Humans" captures the idea perfectly. Session objects, automatic JSON decoding, connection pooling, and transparent redirect handling make it the go-to for scripting API calls. Synchronous only; see httpx for async alternatives.

Requests is one of the most downloaded Python packages, and its design influenced HTTP clients in many other languages. It is synchronous, so for async code use HTTPX or aiohttp. Use sessions to reuse connections and always set timeouts, since the default is to wait forever.
