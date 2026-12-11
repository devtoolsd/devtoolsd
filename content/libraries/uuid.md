---
name: uuid
slug: uuid
rank: 60
language: javascript
description: Generates RFC-compliant universally unique identifiers in JavaScript, including time-ordered version 7 IDs.
logo: https://github.com/uuidjs.png?size=96
website: https://github.com/uuidjs/uuid
github: uuidjs/uuid
year: 2010
pricing: free
open_source: true
license: MIT
library_type: utility
tags: [uuid, identifiers, random, nodejs, browser]
frameworks: []
related_libraries: []
---

The `uuid` package produces v4 random IDs and newer time-ordered v7 IDs that index better in databases. It works in Node and browsers and is one of the most downloaded packages on npm.

Modern runtimes provide `crypto.randomUUID()`, which removes the need for a dependency in many cases. Use v7 when you want sortable identifiers for primary keys.
