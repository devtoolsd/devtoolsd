---
name: Pino
slug: pino
rank: 66
language: javascript
description: Extremely fast JSON logger for Node.js that moves formatting and transport work off the main thread.
logo: https://github.com/pinojs.png?size=96
website: https://getpino.io
github: pinojs/pino
year: 2016
pricing: free
open_source: true
license: MIT
library_type: logging
tags: [logging, json, nodejs, performance, structured]
frameworks: [fastify, express, nestjs]
related_libraries: []
---

Pino writes one JSON object per line and does as little work as possible while doing it, which keeps logging from slowing your server. Pretty printing and shipping to other systems happen in separate processes or worker threads called transports.

Fastify uses it by default, and adapters exist for Express and NestJS. Structured JSON logs flow neatly into Loki, Elasticsearch, and cloud logging services.

The raw output is not pleasant to read in development, so pipe it through `pino-pretty`. It encourages logging objects with fields rather than interpolated strings, which makes searching production logs easier. It is the safe choice for performance-sensitive Node services.
