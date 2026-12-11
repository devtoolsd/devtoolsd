---
name: PyJWT
slug: pyjwt
rank: 56
language: python
description: Python library for encoding and decoding JSON Web Tokens with support for HMAC, RSA, and ECDSA signatures.
website: https://pyjwt.readthedocs.io
github: jpadilla/pyjwt
year: 2012
pricing: free
open_source: true
license: MIT
library_type: crypto
tags: [jwt, authentication, tokens, security, python]
frameworks: [fastapi, flask, django]
related_libraries: [cryptography]
---

PyJWT creates and verifies tokens used for stateless authentication. Pass the allowed algorithms explicitly when decoding, set expirations, and validate audience and issuer claims.

JWT mistakes are common, such as accepting unsigned tokens, so follow the docs closely. For full OAuth or OpenID flows, use a library such as Authlib.
