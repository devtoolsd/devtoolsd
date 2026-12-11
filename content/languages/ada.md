---
name: Ada
slug: ada
rank: 42
description: Safety-critical systems language mandated by the US DoD, used in aerospace, defence, and railway control systems.
website: https://ada-lang.io
github: AdaCore/gcc
year: 1980
paradigm: [imperative, concurrent, oop]
typing: static
compilation: compiled
tags: [safety-critical, aerospace, defence, embedded, real-time]
---

Ada was designed to be readable, verifiable, and correct, features that matter when software controls aircraft, missiles, or train signalling systems. Its strong typing, range constraints, and tasking model prevent entire categories of bugs at compile time. SPARK, a formally verifiable subset of Ada, is used to prove software correctness in safety-critical domains.

Ada is still chosen where failure is expensive, including avionics, railway signalling, and space systems. The SPARK subset adds formal verification, so you can prove properties such as the absence of runtime errors, and the GNAT toolchain is available as free software. Interest has grown again as the industry looks for safer systems languages.
