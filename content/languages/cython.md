---
name: Cython
slug: cython
rank: 40
description: Optimizing compiler and language that turns Python-like code with C type annotations into fast C extensions.
website: https://cython.org
github: cython/cython
year: 2007
paradigm: [oop, imperative, scripting]
typing: gradual
compilation: transpiled
featured: false
tags: [python, performance, c-extensions, scientific-computing]
---

Cython takes Python code, lets you add C type declarations, and compiles it to C that Python can import as a module. Where a tight numerical loop might run a hundred times faster, the rest of your program remains ordinary Python. It also makes wrapping C and C++ libraries straightforward.

Large parts of scientific Python, including pandas, scikit-learn, and SciPy, use it for their performance-critical code.

Newer options compete. Rust with PyO3, Numba, and the Mojo language approach the same problem from different angles, and recent CPython versions have gotten faster on their own. Reach for Cython when you have a measured hot spot or need to bind existing C code.
