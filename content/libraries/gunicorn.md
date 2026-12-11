---
name: Gunicorn
slug: gunicorn
rank: 64
language: python
description: Pre-fork WSGI HTTP server for Unix that runs Python web applications like Django and Flask in production.
website: https://gunicorn.org
github: benoitc/gunicorn
year: 2010
pricing: free
open_source: true
license: MIT
library_type: http
tags: [wsgi, server, python, production, workers]
frameworks: [django, flask]
related_libraries: [uvicorn]
---

Gunicorn, short for Green Unicorn, runs your WSGI app with multiple worker processes managed by a master. It restarts workers that crash, handles graceful reloads, and is simple to configure, so it became the default production server for Django and Flask.

It pairs with Nginx as a reverse proxy, and with Uvicorn workers it can also serve ASGI applications.

It does not run on Windows. Choose the number of workers based on CPU cores and the type of work, since blocking code needs more workers or threads. In containers, many teams run a single Gunicorn process per container and scale horizontally.
