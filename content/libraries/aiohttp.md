---
name: aiohttp
slug: aiohttp
rank: 66
language: python
description: Asynchronous HTTP client and server framework for asyncio, with WebSocket support and a rich middleware system.
logo: https://github.com/aio-libs.png?size=96
website: https://docs.aiohttp.org
github: aio-libs/aiohttp
year: 2013
pricing: free
open_source: true
license: Apache-2.0
library_type: http
tags: [http, async, asyncio, websocket, client]
frameworks: [fastapi, starlette]
related_libraries: [httpx, requests]
---

aiohttp was among the first serious asyncio libraries, and it serves both as a client for making many concurrent HTTP requests and as a lightweight web server. Sessions pool connections, and streaming and WebSockets are first-class.

It is common in scrapers, bots, and services that fan out to many APIs. It also powers parts of larger tools.

httpx offers a more requests-like API with both sync and async clients, which many developers prefer for application code. aiohttp can be faster in raw concurrency and has a mature server side. Choose it for high-volume async networking.
