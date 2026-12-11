---
name: Chakra UI
slug: chakra-ui
rank: 58
language: typescript
description: Accessible, composable React component library with a friendly style-props API and built-in dark mode support.
logo: https://github.com/chakra-ui.png?size=96
website: https://chakra-ui.com
github: chakra-ui/chakra-ui
year: 2019
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [ui, components, react, accessibility, theming]
related_frameworks: [material-ui, mantine, shadcn-ui]
features:
  - "Accessible components following WAI-ARIA patterns"
  - "Style props and a design token system"
  - "Color mode and theming support"
  - "Version 3 built on Ark UI"
install:
  npm: "npm install @chakra-ui/react @emotion/react"
---

Chakra UI aims to make building accessible interfaces comfortable. Components follow WAI-ARIA guidelines, and style props let you write `<Box p={4} bg="gray.100">` instead of a separate stylesheet. A token-based theme controls spacing, colors, and typography.

Version 3 rebuilt it on top of Ark UI for more flexibility, which required migration effort from earlier versions.

It sits in a crowded space with Mantine, MUI, and shadcn/ui. Chakra's appeal is its approachable API and good defaults, and its weakness is that CSS-in-JS runtime costs and the migration churn pushed some teams elsewhere. It is a fine choice for apps that value accessibility and speed of development.
