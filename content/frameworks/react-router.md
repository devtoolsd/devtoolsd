---
name: React Router
slug: react-router
rank: 82
language: typescript
description: The standard routing library for React, which in version 7 absorbed Remix's full-stack features including loaders, actions, and server rendering.
logo: https://github.com/remix-run.png?size=96
website: https://reactrouter.com
github: remix-run/react-router
year: 2014
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [routing, react, ssr, loaders, spa]
related_frameworks: [remix, nextjs, tanstack-start]
features:
  - "Declarative and data-router APIs for client-side navigation"
  - "Framework mode with loaders, actions, and SSR"
  - "Nested routes and layouts"
  - "Works as a library or as a full framework with Vite"
install:
  npm: "npm install react-router"
---

React Router has been the default way to add pages to a React app for over a decade. Version 6 introduced data routers with loaders and actions, and version 7 folded the Remix framework into it, so the same package can act as a simple router or as a full-stack framework with server rendering built on Vite.

Nested routes are its signature idea: each part of the URL maps to a part of the layout and loads its own data, which avoids waterfalls and keeps navigation fast.

Upgrading across major versions has been bumpy for some projects. If you start a new server-rendered React project, compare it with Next.js and TanStack Start. For a plain single-page app, it remains the obvious routing choice.
