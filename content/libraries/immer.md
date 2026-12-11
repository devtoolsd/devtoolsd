---
name: Immer
slug: immer
rank: 68
language: javascript
description: Create the next immutable state by mutating a draft, structural sharing under the hood, zero boilerplate.
website: https://immerjs.github.io/immer/
github: immerjs/immer
year: 2017
pricing: free
open_source: true
license: MIT
library_type: state
tags: [immutable, state, redux, javascript, typescript]
frameworks: [react, nextjs, remix]
related_libraries: [lodash]
---

Immer lets you write update logic by directly mutating a draft object, it records changes via Proxy and produces a new immutable value using structural sharing. Used as Redux Toolkit's default update mechanism, it eliminates the spread-heavy reducer pattern without sacrificing immutability guarantees.

Immer lets you write code that appears to mutate state in place while producing a new immutable value, using proxies behind the scenes. It underlies Redux Toolkit's reducers, and it can be used with React's `useState` or Zustand. The cost is a small runtime overhead and some care around class instances, but for nested state updates it removes a lot of error-prone spreading.
