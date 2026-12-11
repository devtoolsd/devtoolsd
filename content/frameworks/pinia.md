---
name: Pinia
slug: pinia
rank: 62
language: typescript
description: Official state management library for Vue with a simple store API, TypeScript support, and devtools integration.
logo: https://github.com/vuejs.png?size=96
website: https://pinia.vuejs.org
github: vuejs/pinia
year: 2019
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [vue, state-management, stores, typescript]
related_frameworks: [vue, nuxt]
features:
  - "Stores defined with the composition API or options"
  - "No mutations, only state, getters, and actions"
  - "Excellent TypeScript inference"
  - "Devtools support and SSR compatibility"
install:
  npm: "npm install pinia"
---

Pinia replaced Vuex as the recommended store for Vue. A store is a small module with state and actions, and components use it through composables, with no boilerplate around mutations.

Nuxt integrates it directly. For simple apps, composables and `ref` may be enough, and Pinia adds structure and devtools when state grows.
