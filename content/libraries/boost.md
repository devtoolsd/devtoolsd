---
name: Boost
slug: boost
rank: 74
language: cpp
description: Collection of peer-reviewed, portable C++ libraries, many of which later became part of the C++ standard.
logo: https://github.com/boostorg.png?size=96
website: https://www.boost.org
github: boostorg/boost
year: 1998
pricing: free
open_source: true
license: BSL-1.0
library_type: utility
tags: [cpp, libraries, asio, filesystem, standard]
frameworks: []
related_libraries: [fmtlib, nlohmann-json]
---

Boost is where many features of modern C++ were proven before standardization, including smart pointers, regular expressions, threading, and filesystem. It contains well over a hundred libraries covering networking with Asio, graphs, math, parsing, and containers, all under a permissive license.

Asio in particular is the backbone of a lot of high-performance C++ servers, and Beast builds HTTP and WebSocket on top.

Much of it is header-only, but compile times can be heavy, and the full distribution is big. Since the standard library has absorbed many pieces, check whether `std` already covers your needs before pulling in Boost.
