---
name: Zustand
slug: zustand
rank: 84
language: typescript
description: Small, fast state management for React using a simple hook-based store, with no providers or boilerplate.
logo: https://github.com/pmndrs.png?size=96
website: https://zustand.docs.pmnd.rs
github: pmndrs/zustand
year: 2019
pricing: free
open_source: true
license: MIT
library_type: state
tags: [state-management, react, hooks, store, minimal]
frameworks: [react, nextjs, react-native]
related_libraries: [immer, tanstack-query, redux-toolkit]
---

Zustand, German for "state," gives you a store defined as a function and consumed as a hook. `const bears = useStore(s => s.bears)` subscribes a component to just that slice, so only components that use changed data re-render. There is no provider to wrap your app in.

Middleware adds persistence, devtools, and Immer-style updates, and the library works outside React too. It comes from the Poimandres collective, which also makes React Three Fiber.

It does not enforce structure, which suits small and mid-sized apps and can lead to messy stores in big ones. For server data, pair it with TanStack Query rather than putting fetched data in the store. It has become the default lightweight choice.
