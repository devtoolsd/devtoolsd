---
name: cryptography
slug: cryptography
rank: 70
language: python
description: Python package providing cryptographic recipes and primitives, including TLS-ready certificates, hashing, and encryption, with parts implemented in Rust.
logo: https://github.com/pyca.png?size=96
website: https://cryptography.io
github: pyca/cryptography
year: 2013
pricing: free
open_source: true
license: Apache-2.0 OR BSD-3-Clause
library_type: crypto
tags: [crypto, tls, x509, encryption, python]
frameworks: [django, fastapi]
related_libraries: [requests]
---

The package offers a high-level interface called Fernet for safe symmetric encryption and low-level primitives for those who need them, as well as X.509 certificate handling. It underpins pip, requests, and many other tools.

Rust now implements parts of it, which improved safety. Prefer the high-level recipes unless you know exactly why you need the primitives.
