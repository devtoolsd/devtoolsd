---
name: jsonwebtoken
slug: jsonwebtoken
rank: 56
language: javascript
description: Widely used Node.js library for signing and verifying JSON Web Tokens, the standard format for stateless authentication claims.
logo: https://github.com/auth0.png?size=96
website: https://github.com/auth0/node-jsonwebtoken
github: auth0/node-jsonwebtoken
year: 2012
pricing: free
open_source: true
license: MIT
library_type: crypto
tags: [jwt, authentication, tokens, security, nodejs]
frameworks: [express]
related_libraries: []
---

jsonwebtoken signs and verifies JWTs with HMAC or RSA keys, and is the default in many Express tutorials. Keep tokens short-lived, validate the algorithm explicitly, and never put secrets in the payload.

JWTs are often misused as session replacements without a way to revoke them. Libraries such as jose support modern runtimes and standards in more depth.
