---
name: Testing Library
slug: testing-library
rank: 82
language: javascript
description: Family of utilities for testing UI components the way users interact with them, by role and text instead of implementation details.
logo: https://github.com/testing-library.png?size=96
website: https://testing-library.com
github: testing-library/react-testing-library
year: 2018
pricing: free
open_source: true
license: MIT
tool_type: testing
tags: [testing, react, dom, accessibility, components]
related_frameworks: [jest, vitest, cypress, playwright]
features:
  - "Queries such as getByRole and getByLabelText"
  - "Encourages tests that mirror user behavior"
  - "Packages for React, Vue, Svelte, Angular, and plain DOM"
  - "user-event library simulates realistic interaction"
install:
  npm: "npm install -D @testing-library/react @testing-library/user-event"
---

Testing Library's guiding principle is that the more your tests resemble how users use your software, the more confidence they give you. Instead of reaching into component state, you find a button by its accessible role and name, click it with `user-event`, and check what appears on screen.

That style makes tests survive refactors, and it nudges you toward accessible markup, since elements that are hard to query by role are often hard to use with a screen reader. Kent C. Dodds started it, and it is the standard for React component testing.

It runs on top of a test runner such as Jest or Vitest and a DOM environment like jsdom. It is not a replacement for end-to-end tests, which still catch problems that component tests cannot.
