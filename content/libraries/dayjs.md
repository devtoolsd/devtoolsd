---
name: Day.js
slug: dayjs
rank: 66
language: javascript
description: Minimalist 2 KB date library with a Moment.js-compatible API, immutable operations, and plugins for extra features.
website: https://day.js.org
github: iamkun/dayjs
year: 2018
pricing: free
open_source: true
license: MIT
library_type: utility
tags: [dates, time, moment-alternative, immutable, i18n]
frameworks: [react, vue, angular]
related_libraries: [date-fns, lodash]
---

Day.js replaced Moment.js for a lot of projects by offering nearly the same chainable API in a fraction of the size. `dayjs().add(7, 'day').format('YYYY-MM-DD')` works the way Moment users expect, and objects are immutable.

Plugins add features like time zones, relative time, and custom parsing, loaded only if needed.

date-fns takes a functional approach with tree-shakeable functions and is a strong alternative, and the Temporal API will eventually give JavaScript native, correct date handling. For now, Day.js is the easy migration path from Moment.
