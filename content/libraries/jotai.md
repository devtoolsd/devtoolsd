---
name: Jotai
slug: jotai
rank: 62
language: typescript
description: Primitive and flexible state management for React based on atoms, which are small pieces of state that compose.
logo: https://github.com/pmndrs.png?size=96
website: https://jotai.org
github: pmndrs/jotai
year: 2020
pricing: free
open_source: true
license: MIT
library_type: state
tags: [state-management, react, atoms, hooks, minimal]
frameworks: [react, nextjs]
related_libraries: [zustand, redux-toolkit]
---

Jotai models state as atoms, which can be derived from other atoms. Components subscribe only to the atoms they read, so updates stay targeted without manual selectors.

It was created by Daishi Kato, who also maintains Zustand. Choose Jotai when state is naturally fine-grained or derived, and Zustand when you prefer a single store.
