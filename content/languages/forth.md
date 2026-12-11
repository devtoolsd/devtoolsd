---
name: Forth
slug: forth
rank: 24
description: Stack-based, extensible language used in embedded systems, bootstrapping, and as the base of OpenFirmware.
website: https://forth.com
year: 1970
paradigm: [stack-based, concatenative, imperative]
typing: untyped
compilation: compiled
tags: [embedded, systems, stack-based, bootstrapping, minimalist]
---

Forth is built around a data stack and a return stack, all operations push and pop values. Its self-hosting compiler can be implemented in under 1000 words of machine code, making it popular for bootstrapping systems with minimal resources. OpenFirmware (used in Sun, Apple PowerPC, and OLPC machines) is implemented in Forth, as are many embedded microcontroller environments.

Forth was designed for tiny computers, and it has run on satellites, boot firmware, and microcontrollers. You build programs by defining small words that combine on a stack, so the language grows with your problem. Many programmers write their own Forth to learn how languages work, since a minimal one is surprisingly small.
