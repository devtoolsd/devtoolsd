---
name: Helmet
slug: helmet
rank: 52
language: javascript
description: Express middleware that sets HTTP security headers such as Content-Security-Policy and Strict-Transport-Security with sensible defaults.
logo: https://github.com/helmetjs.png?size=96
website: https://helmet.js.org
github: helmetjs/helmet
year: 2012
pricing: free
open_source: true
license: MIT
library_type: other
tags: [security, http-headers, express, csp, middleware]
frameworks: [express]
related_libraries: []
---

One line of `app.use(helmet())` adds a set of protective headers that reduce risks like clickjacking and MIME sniffing. The default Content Security Policy is strict and may need tuning for your assets.

Security headers are only one layer. Test them with tools such as Mozilla Observatory.
