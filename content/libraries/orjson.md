---
name: orjson
slug: orjson
rank: 52
language: python
description: Fast JSON library for Python written in Rust that serializes dataclasses, datetimes, and NumPy arrays natively and outperforms the standard json module.
website: https://github.com/ijl/orjson
github: ijl/orjson
year: 2018
pricing: free
open_source: true
license: Apache-2.0 OR MIT
library_type: serialization
tags: [json, performance, rust, python, serialization]
frameworks: [fastapi]
related_libraries: [pydantic]
---

orjson returns bytes, not a string, and does a lot of useful conversions on its own. It is often the fastest way to encode large JSON responses in Python.

It is stricter than the standard library, for example about non-string keys. FastAPI offers an ORJSONResponse class that uses it.
