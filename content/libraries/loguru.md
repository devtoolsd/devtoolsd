---
name: Loguru
slug: loguru
rank: 56
language: python
description: Python logging made simple, with one ready-to-use logger, colorful output, rotation, and structured exception tracebacks.
website: https://loguru.readthedocs.io
github: Delgan/loguru
year: 2017
pricing: free
open_source: true
license: MIT
library_type: logging
tags: [logging, python, rotation, tracebacks, simple]
frameworks: []
related_libraries: [rich]
---

Python's standard `logging` module is powerful and awkward. Loguru gives you a single `logger` object you can import and use immediately, with colors, timestamps, and rotation configured in one call: `logger.add("app.log", rotation="10 MB")`.

Its exception formatting, which shows variable values in tracebacks when you ask, makes debugging faster.

Libraries should still use the standard `logging` module so applications can control output, and bridging between the two takes a few lines. For scripts and applications that just want clean logs, Loguru is a delight.
