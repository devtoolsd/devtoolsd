---
name: Qwik
slug: qwik
rank: 52
language: typescript
description: Framework built around resumability, which skips hydration and loads JavaScript only when the user interacts.
logo: https://github.com/QwikDev.png?size=96
website: https://qwik.dev
github: QwikDev/qwik
year: 2022
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [ssr, resumability, performance, jsx, builder-io]
related_frameworks: [solid, react, astro, nextjs]
features:
  - "Resumable apps that continue from the server-rendered HTML"
  - "Fine-grained lazy loading of code on interaction"
  - "JSX syntax familiar to React developers"
  - "Qwik City for routing and data loading"
install:
  npm: "npm create qwik@latest"
---

Most frameworks render on the server, then download JavaScript and rebuild the page's state in the browser, an expensive step called hydration. Qwik serializes the app state into the HTML and resumes from there, so almost no JavaScript runs on page load. Code is fetched in small pieces when someone clicks or scrolls.

That makes it very fast on slow devices, and it uses JSX, so React developers can read it. Builder.io, the company behind it, created it by Miško Hevery, who also made AngularJS.

The lazy-loading model has rules, such as serializable state and special function boundaries, that take adjusting to. The ecosystem is smaller than React's. It is worth a look for content-heavy and e-commerce sites where first-load performance drives revenue.
