---
name: NgRx
slug: ngrx
rank: 44
language: typescript
description: Redux-inspired state management for Angular built on RxJS, with stores, effects, and signals-based tools.
logo: https://github.com/ngrx.png?size=96
website: https://ngrx.io
github: ngrx/platform
year: 2016
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [angular, state-management, rxjs, redux, signals]
related_frameworks: [angular]
features:
  - "Store, actions, reducers, and selectors"
  - "Effects for side effects"
  - "SignalStore for a lighter approach"
  - "Devtools and schematics"
install:
  npm: "ng add @ngrx/store"
---

NgRx brings the Redux pattern to Angular with RxJS observables. It gives large applications a predictable way to manage shared state and side effects, with strong debugging tools.

The boilerplate is heavy for small apps, and Angular's signals have encouraged lighter options, which NgRx's SignalStore addresses. Use it when many developers need to reason about complex state.
