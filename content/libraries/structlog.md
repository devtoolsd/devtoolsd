---
name: structlog
slug: structlog
rank: 48
language: python
description: Structured logging for Python that outputs key-value events as JSON or colorful console text and integrates with the standard logging module.
website: https://www.structlog.org
github: hynek/structlog
year: 2013
pricing: free
open_source: true
license: Apache-2.0 OR MIT
library_type: logging
tags: [logging, structured, json, observability, python]
frameworks: [django, fastapi]
related_libraries: [loguru]
---

structlog treats a log entry as a dictionary of context. You bind values such as a request ID once, and every later log line carries them, ready for machine parsing in your log platform.

It is more configurable than Loguru and fits production services. A little setup is needed to route standard library logs through the same processors.
