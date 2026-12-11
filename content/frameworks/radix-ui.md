---
name: Radix UI
slug: radix-ui
rank: 70
language: typescript
description: Low-level, unstyled, accessible React primitives for building design systems, powering libraries such as shadcn/ui.
logo: https://github.com/radix-ui.png?size=96
website: https://www.radix-ui.com
github: radix-ui/primitives
year: 2020
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [ui, primitives, react, accessibility, headless]
related_frameworks: [shadcn-ui, react, tailwindcss]
features:
  - "Unstyled primitives such as Dialog, Popover, and Tabs"
  - "Keyboard navigation and focus management handled"
  - "Composable parts you style yourself"
  - "Used by shadcn/ui and many design systems"
install:
  npm: "npm install @radix-ui/react-dialog"
---

Radix UI provides the behavior of common interface elements without any styling. A dialog, dropdown menu, or tooltip gets correct focus trapping, keyboard support, and ARIA attributes, and you apply your own CSS. That separation is what makes it a good foundation for custom design systems.

Each primitive is a separate package, so you add only what you need. It underpins shadcn/ui, which made it very widely used.

Getting accessibility right yourself is surprisingly hard, and Radix saves you from many subtle bugs. Maintenance pace has been a topic of discussion in the community, and alternatives such as React Aria and Base UI have gained attention. It remains a dependable choice.
