---
name: Janet
slug: janet
rank: 19
description: Lightweight Lisp/Clojure-inspired language designed for embedding and scripting, a single C file, no external dependencies.
website: https://janet-lang.org
github: janet-lang/janet
year: 2019
paradigm: [functional, lisp, scripting]
typing: dynamic
compilation: compiled
tags: [lisp, embedded, scripting, clojure-like, lightweight]
---

Janet is a Lisp that compiles to bytecode and is easy to embed in C applications. Its persistent data structures, coroutines, and macro system make it expressive for scripting and configuration. The entire runtime fits in a few hundred KB, making it suitable for resource-constrained environments. It is used as the build system DSL for jpm (Janet's package manager).

Janet includes parsing expression grammars in its core library, which makes writing small parsers easy, and it can be embedded in a C program with a single file. The community has produced good learning material, including the book Janet for Mortals. It suits people who like small, hackable languages.
