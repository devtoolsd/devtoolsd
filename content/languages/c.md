---
name: C
slug: c
rank: 89
description: The foundational systems language, close to the metal, fast, and still driving operating systems, embedded firmware, and compilers.
logo: https://upload.wikimedia.org/wikipedia/commons/1/18/C_Programming_Language.svg
website: https://en.wikipedia.org/wiki/C_(programming_language)
year: 1972
paradigm: [imperative, procedural, systems]
typing: static
compilation: compiled
tags: [systems, embedded, os, performance, compilers]
---

C was designed to write Unix and has since become the lingua franca of systems programming. Nearly every operating system kernel, embedded microcontroller, and runtime (including Python and Ruby) has C at its core. Its manual memory model and minimal runtime overhead make it irreplaceable for performance-critical software.

Because C gives direct control over memory, it also makes it easy to create buffer overflows and other bugs, which is why sanitizers, static analysis, and careful review are standard practice. Operating systems, databases, and embedded devices still lean on it heavily. Rust and Zig are the modern alternatives, but C's portability and the sheer amount of existing code keep it relevant.
