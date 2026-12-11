---
name: "{fmt}"
slug: fmtlib
rank: 70
language: cpp
description: Fast, safe, and expressive string formatting library for C++, the basis for std::format in C++20.
website: https://fmt.dev
github: fmtformat/fmt
year: 2012
pricing: free
open_source: true
license: MIT
library_type: utility
tags: [formatting, strings, cpp, modern-cpp, output, logging]
related_libraries: [nlohmann-json]
---

`{fmt}` is significantly faster than `printf` and `std::cout`, its compile-time format string checking catches errors before runtime. It became the blueprint for `std::format` in C++20 and supports custom formatters for user-defined types. Used in spdlog, Qt, and many systems-level projects.

fmt is the basis for `std::format` in C++20, so learning it prepares you for the standard library. It is compiled with strong attention to speed and binary size, and supports compile-time format string checks. Many projects use it for logging and error messages, and it is a safer replacement for printf-style formatting.
