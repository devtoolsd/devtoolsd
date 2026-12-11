---
name: Redux Toolkit
slug: redux-toolkit
rank: 78
language: typescript
description: Official, opinionated toolset for efficient Redux development, with slices, immutable updates, and RTK Query for data fetching.
logo: https://github.com/reduxjs.png?size=96
website: https://redux.js.org/toolkit/
github: reduxjs/redux-toolkit
year: 2019
pricing: free
open_source: true
license: MIT
library_type: state
tags: [state-management, redux, react, typescript, rtk-query]
frameworks: [react, nextjs]
related_libraries: [zustand, immer, tanstack-query]
---

Redux Toolkit is how you are meant to write Redux now. `createSlice` generates actions and reducers together, Immer lets you write mutations that stay immutable, and the store comes configured with sensible defaults and devtools. The boilerplate that made Redux notorious is mostly gone.

RTK Query adds data fetching and caching built on the same store, similar to TanStack Query.

Many large and older React codebases use Redux, so knowing it matters for jobs. For new, smaller apps, Zustand or built-in context may be lighter. Redux's strict patterns and tooling shine when many developers need to reason about shared state.
