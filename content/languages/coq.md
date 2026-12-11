---
name: Coq
slug: coq
rank: 22
description: Interactive proof assistant based on the Calculus of Constructions, used to formally verify compiler correctness and mathematical theorems.
website: https://coq.inria.fr
github: coq/coq
year: 1989
paradigm: [functional, dependent-types]
typing: static
compilation: compiled
tags: [proof-assistant, formal-verification, type-theory, academic, compilers]
---

Coq is one of the most widely used proof assistants in computer science. The CompCert formally verified C compiler was proved correct in Coq, as was the seL4 microkernel. Coq proofs are checked by a small trusted kernel, making it applicable to safety-critical certification. Coq is now renamed Rocq following a 2024 community decision.

The project is now called Rocq, though many materials still use the name Coq. Proofs are written with tactics that build up terms checked by a small trusted kernel, and the Software Foundations books are the standard way to learn. It is a serious tool for verification research, with a steep learning curve.
