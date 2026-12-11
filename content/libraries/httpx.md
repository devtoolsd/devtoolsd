---
name: HTTPX
slug: httpx
rank: 78
language: python
description: Fully featured async HTTP client for Python, Requests-compatible API with HTTP/2 and async/await support.
website: https://www.python-httpx.org
github: encode/httpx
year: 2019
pricing: free
open_source: true
license: BSD-3-Clause
library_type: http
tags: [http, async, python, http2, networking, rest]
frameworks: [fastapi, starlette]
related_libraries: [requests, pydantic]
---

HTTPX is the modern async successor to Requests, it provides the same intuitive API with native `async/await` support, HTTP/2, and connection timeouts. Its sync client is a drop-in Requests replacement while the async client pairs naturally with FastAPI and Starlette applications.

HTTPX supports both synchronous and asynchronous clients, HTTP/2, and connection pooling, and it keeps an API close to requests so migration is easy. It can also call ASGI applications directly in tests, which is handy for FastAPI projects. If you need a high volume of concurrent requests, compare it with aiohttp for your workload.
