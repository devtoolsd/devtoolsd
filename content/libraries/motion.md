---
name: Motion
slug: motion
rank: 76
language: typescript
description: Animation library for React and JavaScript, formerly Framer Motion, with declarative animations, gestures, and layout transitions.
logo: https://github.com/motiondivision.png?size=96
website: https://motion.dev
github: motiondivision/motion
year: 2019
pricing: free
open_source: true
license: MIT
library_type: other
tags: [animation, react, gestures, transitions, ui]
frameworks: [react, nextjs]
related_libraries: [zustand]
---

Motion makes animation in React feel declarative. Replace a `div` with `motion.div`, set `animate={{ x: 100 }}`, and it transitions with a spring. Layout animations, drag gestures, and exit animations for removed elements are built in, which are all hard to do by hand.

It started as Framer Motion and was spun out as an independent project named Motion, with versions for plain JavaScript and Vue as well as React.

Animations cost performance and can annoy users who prefer reduced motion, so respect that setting and animate transform and opacity where possible. The bundle size is meaningful, though a smaller entry point exists. It is the go-to for polished interface animation.
