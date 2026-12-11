---
name: CSS
slug: css
rank: 95
description: Style sheet language that controls layout, color, typography, and animation of web pages, now with grid, container queries, and nesting.
website: https://www.w3.org/Style/CSS
github: w3c/csswg-drafts
year: 1996
paradigm: [declarative, style-sheet]
featured: false
tags: [web, styling, layout, frontend, design]
---

CSS describes how HTML looks: colors, spacing, fonts, positioning, and motion. It has existed since 1996, and for many years layout was its notorious weakness. Flexbox and Grid changed that, and today you can build complex, responsive layouts without hacks.

Recent additions have made it far more capable. Container queries let components respond to their own size, nesting removes some need for preprocessors, `:has()` selects parents based on their children, cascade layers tame specificity fights, and view transitions animate between pages. Custom properties provide runtime theming, which is how dark mode is usually done.

The cascade, specificity, and inheritance remain the concepts people struggle with, and understanding them saves hours of fighting styles. Tailwind and CSS-in-JS libraries are conveniences built on top, not replacements, so learning the underlying language pays off whichever tool you pick.
