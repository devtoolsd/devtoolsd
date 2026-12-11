---
name: Numba
slug: numba
rank: 62
language: python
description: JIT compiler that translates a subset of Python and NumPy code into fast machine code using LLVM, often with a single decorator.
logo: https://github.com/numba.png?size=96
website: https://numba.pydata.org
github: numba/numba
year: 2012
pricing: free
open_source: true
license: BSD-2-Clause
library_type: other
tags: [jit, performance, numpy, gpu, llvm]
frameworks: []
related_libraries: [faiss]
---

Add `@njit` to a numeric function, and Numba compiles it on first call, often giving speedups of tens or hundreds of times for loops over arrays. It also supports CUDA kernels.

It handles only a restricted subset of Python, and compile time adds a delay. For general speedups, consider Cython, Rust extensions, or new JIT work in CPython.
