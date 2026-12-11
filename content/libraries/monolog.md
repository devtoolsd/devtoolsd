---
name: Monolog
slug: monolog
rank: 66
language: php
description: Standard PHP logging library that sends logs to files, databases, Slack, and many other destinations through handlers.
website: https://github.com/Seldaek/monolog
github: Seldaek/monolog
year: 2011
pricing: free
open_source: true
license: MIT
library_type: logging
tags: [logging, php, psr-3, handlers, laravel]
frameworks: [laravel, symfony]
related_libraries: [guzzle]
---

Monolog implements the PSR-3 logging interface and routes messages through handlers and processors. A single logger can write errors to a file, send critical ones to Slack, and attach request context to every line.

Laravel and Symfony use it by default, so you already depend on it if you build in either. The `LineFormatter` and JSON formatters shape the output.

Learn the log levels and use context arrays instead of building strings, so tools can index fields. It is stable and widely understood, which is exactly what you want from a logging library.
