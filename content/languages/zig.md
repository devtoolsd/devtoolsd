---
name: Zig
slug: zig
rank: 62
description: Modern systems language aiming to replace C, explicit, no hidden allocations, and with a powerful compile-time metaprogramming model.
logo: https://upload.wikimedia.org/wikipedia/commons/b/b3/Zig_logo_2020.svg
website: https://ziglang.org
github: ziglang/zig
year: 2016
paradigm: [systems, imperative]
typing: static
compilation: compiled
tags: [systems, embedded, performance, wasm, c-interop]
---

Zig targets the same use cases as C, operating systems, embedded firmware, compilers, but with a design that eliminates undefined behaviour, makes allocations explicit, and provides powerful `comptime` metaprogramming without macros or templates. Zig can cross-compile C/C++ projects and is used as a drop-in C toolchain by projects like Bun and TigerBeetle.

Zig's comptime feature replaces macros and generics with ordinary code run at compile time, and `zig cc` offers easy cross-compilation for C projects. Bun, TigerBeetle, and Ghostty are written in it. It has not reached 1.0, so expect breaking changes between releases.
