---
name: Tenacity
slug: tenacity
rank: 50
language: python
description: General-purpose retrying library for Python with decorators for stop conditions, waits, and exception filters.
website: https://tenacity.readthedocs.io
github: jd/tenacity
year: 2016
pricing: free
open_source: true
license: Apache-2.0
library_type: utility
tags: [retry, resilience, python, backoff, decorator]
frameworks: []
related_libraries: [requests, httpx]
---

Calling flaky services without retries is a recipe for midnight pages. Tenacity wraps a function with a decorator, such as `@retry(stop=stop_after_attempt(5), wait=wait_exponential())`, and handles the loop, exponential backoff, and which exceptions to catch.

It works for synchronous and async code and is widely used inside SDKs, including those for LLM APIs.

Be careful retrying operations that are not idempotent, and add jitter to avoid many clients retrying together. For HTTP-specific needs, some clients have built-in retry settings. Tenacity is the general tool when you need more control.
