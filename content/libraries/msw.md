---
name: Mock Service Worker
slug: msw
rank: 66
language: typescript
description: API mocking library that intercepts requests at the network level, so the same handlers work in tests, Storybook, and the browser.
logo: https://github.com/mswjs.png?size=96
website: https://mswjs.io
github: mswjs/msw
year: 2018
pricing: free
open_source: true
license: MIT
library_type: testing
tags: [mocking, testing, api, service-worker, fetch]
frameworks: [react, nextjs, vue]
related_libraries: [axios]
---

MSW intercepts outgoing requests instead of replacing your HTTP client, so your app code runs unchanged. In the browser it uses a service worker, and in Node it patches request modules. You describe handlers like `http.get('/api/user', () => HttpResponse.json({...}))`, and every part of your app that calls that URL receives it.

The same handlers serve unit tests, component stories, and local development when the backend is not ready, which avoids maintaining separate mocks.

Mocks can drift from the real API, so keep them aligned with an OpenAPI spec or contract tests. Used well, it makes front-end testing far less fragile than stubbing `fetch` by hand.
