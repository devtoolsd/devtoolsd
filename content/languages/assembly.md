---
name: Assembly
slug: assembly
rank: 58
description: Human-readable representation of machine code, the lowest-level language above raw binary, essential for OS kernels, firmware, and reverse engineering.
website: https://nasm.us
year: 1947
paradigm: [imperative, low-level, systems]
typing: untyped
compilation: assembled
tags: [systems, embedded, os, firmware, reverse-engineering, security]
---

Assembly language maps one-to-one to CPU instructions, giving complete control over registers, memory, and hardware. While rarely used for full applications today, it remains essential for boot loaders, hardware drivers, crypto primitives, and performance-critical hot paths. Popular assemblers include NASM (x86), GAS (GNU), and LLVM's integrated assembler.

Each processor family has its own assembly, whether x86-64, ARM, or RISC-V, so code is not portable between them. People write it for firmware, bootloaders, performance hot spots, and reverse engineering, and reading compiler output is a skill that helps with debugging and security work. Most developers only need to read it, not write it.
