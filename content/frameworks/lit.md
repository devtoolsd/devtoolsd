---
name: Lit
slug: lit
rank: 58
language: typescript
description: Small library from Google for building fast, lightweight web components that work in any framework or none at all.
logo: https://github.com/lit.png?size=96
website: https://lit.dev
github: lit/lit
year: 2018
pricing: free
open_source: true
license: BSD-3-Clause
tool_type: web
tags: [web-components, custom-elements, ui, google, standards]
related_frameworks: [preact, svelte, react]
features:
  - "Reactive properties and declarative templates in a tiny runtime"
  - "Produces standard custom elements with shadow DOM"
  - "Works in React, Vue, Angular, or plain HTML"
  - "Server-side rendering support"
install:
  npm: "npm create vite@latest my-element -- --template lit-ts"
---

Lit helps you write web components, the browser's built-in way to create reusable elements such as `<my-button>`. It adds reactive properties and an efficient templating system on top of the platform, without a virtual DOM, in a package of a few kilobytes.

Because the output is a standard custom element, a Lit component can be dropped into React, Vue, Angular, or a static page. That makes it a favorite for design systems that must serve teams using different frameworks. Companies such as Adobe, Salesforce, and Google use it for this.

Framework integration still has rough edges, particularly with server rendering and form handling. If your whole app uses a single framework, that framework's own components are simpler. Reach for Lit when portability across stacks matters.
