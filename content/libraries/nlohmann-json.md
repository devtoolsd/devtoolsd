---
name: nlohmann/json
slug: nlohmann-json
rank: 74
language: cpp
description: Single-header JSON library for Modern C++, intuitive syntax, STL integration, and no external dependencies.
website: https://json.nlohmann.me
github: nlohmann/json
year: 2013
pricing: free
open_source: true
license: MIT
library_type: serialization
tags: [json, serialization, cpp, modern-cpp, header-only, parsing]
related_libraries: [fmtlib]
---

nlohmann/json is a single `json.hpp` header, drop it in and you have idiomatic C++ JSON with `auto j = json::parse(str)`, subscript access, and STL container integration. It supports BSON, CBOR, MessagePack, and UBJSON alongside JSON. The most starred C++ library on GitHub.

It is a header-only library, so adding it to a project is as easy as including one file. The syntax is designed to feel natural to C++ developers, with conversions to and from standard containers. Parsing large documents is slower than with specialized libraries such as simdjson, so choose based on your performance needs.
