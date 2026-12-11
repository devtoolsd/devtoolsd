---
name: shadcn/ui
slug: shadcn-ui
rank: 88
language: typescript
description: Collection of accessible React components you copy into your own codebase, built on Radix UI and Tailwind CSS.
logo: https://github.com/shadcn-ui.png?size=96
website: https://ui.shadcn.com
github: shadcn-ui/ui
year: 2023
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [ui, components, react, tailwind, radix, design-system]
related_frameworks: [tailwindcss, radix-ui, react, nextjs]
features:
  - "Components are copied into your project, so you own the code"
  - "Built on Radix primitives for accessibility"
  - "CLI adds components and updates registries"
  - "Themeable with CSS variables"
install:
  npm: "npx shadcn@latest init"
---

shadcn/ui is not a package you install and import. You run a CLI that copies component source files, such as Button, Dialog, and Data Table, into your repository, where you can edit them freely. They are written with Radix primitives for accessible behavior and Tailwind for styling.

This ownership model caught on quickly, because you avoid fighting a library's styling API, and it became the default look for many AI-generated interfaces from tools like v0 and Lovable. A registry system lets teams publish their own components the same way.

The tradeoff is maintenance. Upgrades mean merging changes into code you now own. It pairs best with React and Tailwind, with unofficial ports for other frameworks.
