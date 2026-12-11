---
name: Chalk
slug: chalk
rank: 62
language: javascript
description: Terminal string styling for Node.js, adding colors and formatting to console output with a clean chainable API.
logo: https://github.com/chalk.png?size=96
website: https://github.com/chalk/chalk
github: chalk/chalk
year: 2013
pricing: free
open_source: true
license: MIT
library_type: cli
tags: [cli, colors, terminal, nodejs, styling]
frameworks: []
related_libraries: [commander]
---

Chalk makes `console.log(chalk.red.bold('Error'))` print styled text, detecting whether the terminal supports colors and degrading gracefully. It has been among the most downloaded npm packages for years, and many tools depend on it indirectly.

Recent versions are ESM-only, which caused friction for CommonJS projects, so older versions are still pinned in many places.

Node now includes `util.styleText`, which covers simple cases without a dependency. Keep colors meaningful and respect `NO_COLOR` so output stays readable in logs and CI.
