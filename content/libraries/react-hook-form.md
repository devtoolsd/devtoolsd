---
name: React Hook Form
slug: react-hook-form
rank: 82
language: typescript
description: Performant, flexible form library for React that uses uncontrolled inputs to avoid re-rendering on every keystroke.
logo: https://github.com/react-hook-form.png?size=96
website: https://react-hook-form.com
github: react-hook-form/react-hook-form
year: 2019
pricing: free
open_source: true
license: MIT
library_type: validation
tags: [forms, react, hooks, validation, performance]
frameworks: [react, nextjs, remix, react-native]
related_libraries: [zod, tanstack-query]
---

React Hook Form registers inputs with a `useForm` hook and reads their values through refs, so typing in a field does not re-render the entire form. That keeps large forms smooth, and the API is small: `register`, `handleSubmit`, and `formState` cover most needs.

Validation plugs in through resolvers, with official ones for Zod, Yup, and Valibot, so one schema can validate both the client and server. It works in React Native as well.

Controlled components from UI libraries need a `Controller` wrapper, which is a common source of confusion at first. If your forms are simple, native form actions in newer React versions may be enough. For complex, dynamic forms it is the standard.
