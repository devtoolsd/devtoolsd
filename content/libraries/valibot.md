---
name: Valibot
slug: valibot
rank: 50
language: typescript
description: Modular schema validation library for TypeScript with a tiny bundle size, since each function can be tree-shaken.
website: https://valibot.dev
github: open-circle/valibot
year: 2023
pricing: free
open_source: true
license: MIT
library_type: validation
tags: [validation, schema, typescript, tree-shaking, lightweight]
frameworks: [react, nextjs, astro]
related_libraries: [zod]
---

Valibot is a schema validation library designed around small output. Instead of one big object with methods, it exports separate functions such as `object`, `string`, and `minLength`, so bundlers can strip what you do not use. A simple form validator can weigh well under a kilobyte.

The API is close in spirit to Zod's, and many form libraries accept it through resolvers.

Zod has a much larger ecosystem and community, so integrations and answers are easier to find. Valibot makes sense for front-end code where bundle size matters, such as widgets and edge functions.
