---
name: React
slug: react
rank: 98
website: https://react.dev
description: JavaScript library for building user interfaces from components, the foundation of a very large part of the web.
tool_type: framework
pricing: free
open_source: true
license: MIT
github: facebook/react
docs_url: https://react.dev/learn
categories: [web-frameworks]
tags: [ui, components, spa, hooks, javascript, meta]
platforms: [web]
languages: [javascript, typescript]
language: javascript
company: Meta
featured: true
features:
  - Component model with props and state
  - Hooks for state, effects, and context
  - Server Components and Suspense for streaming rendering
  - Works on the web with React DOM and on mobile with React Native
  - Huge ecosystem of libraries and tooling
install: |
  npm create vite@latest my-app -- --template react
---

React turned user interfaces into functions of state. You describe what the screen should look like, and React updates the DOM when data changes. Since its release by Facebook in 2013 it has become the most used front-end library, and skills carry over to React Native for mobile apps.

It is deliberately a library, not a full framework, so most projects add a router, data fetching, and a build setup. Frameworks such as Next.js, React Router, and TanStack Start provide those pieces, and the React team now recommends starting with one of them for new applications.

See the React page in the frameworks section for a fuller description, a quick start, and related tools. If you are learning, practice with small components and state first, and add libraries like TanStack Query and Zustand only when you feel the need.
