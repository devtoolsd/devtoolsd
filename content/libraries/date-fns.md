---
name: date-fns
slug: date-fns
rank: 78
language: javascript
description: Modern JavaScript date utility library, pure functions, immutable, tree-shakeable, and locale-aware.
website: https://date-fns.org
github: date-fns/date-fns
year: 2015
pricing: free
open_source: true
license: MIT
library_type: utility
tags: [dates, utility, immutable, functional, i18n]
frameworks: [react, nextjs, vue, nuxt, svelte]
related_libraries: [lodash]
---

date-fns provides over 200 functions for formatting, parsing, comparing, and manipulating dates. Unlike Moment.js it is immutable, tree-shakeable, and adds nothing to bundle size beyond what you import. The v3 release ships native TypeScript types and ESM-only packages.

Because each function is imported separately, bundlers can drop what you do not use, which keeps front-end bundles small. It works with plain Date objects instead of wrapping them, so it plays well with other libraries. Time zones are handled in a companion package, and the future Temporal API in JavaScript will eventually cover much of this ground natively.
