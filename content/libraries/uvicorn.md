---
name: Uvicorn
slug: uvicorn
rank: 78
language: python
description: Lightning-fast ASGI server for Python, used to run FastAPI, Starlette, and other async web applications.
website: https://uvicorn.dev
github: Kludex/uvicorn
year: 2017
pricing: free
open_source: true
license: BSD-3-Clause
library_type: http
tags: [asgi, server, async, python, http]
frameworks: [fastapi, starlette, django]
related_libraries: [gunicorn]
---

Uvicorn is the server you run to serve an async Python app: `uvicorn main:app`. It speaks the ASGI protocol, supports HTTP/1.1 and WebSockets, and is built on uvloop and httptools for speed.

FastAPI's documentation uses it, and in production it is often run under Gunicorn with Uvicorn workers or on its own in containers with multiple workers.

It handles protocol and concurrency, not your application's logic, so you still need a reverse proxy such as Nginx or Caddy for TLS and static files. Hypercorn and Granian are alternative ASGI servers.
