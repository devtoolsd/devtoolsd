---
name: OpenSSL
slug: openssl
rank: 72
language: c
description: Widely deployed toolkit for TLS and general-purpose cryptography, used by web servers, languages, and operating systems, now under Apache-2.0.
logo: https://github.com/openssl.png?size=96
website: https://www.openssl.org
github: openssl/openssl
year: 1998
pricing: free
open_source: true
license: Apache-2.0
library_type: crypto
tags: [tls, cryptography, certificates, c, security]
frameworks: []
related_libraries: [boost]
---

OpenSSL implements TLS and many cryptographic algorithms, and it ships in nearly every Linux distribution. The 2014 Heartbleed bug highlighted how much depends on it and led to investment in its maintenance.

The command-line tool is handy for inspecting certificates and testing connections. Alternatives like BoringSSL, LibreSSL, and rustls exist, and new projects often prefer higher-level TLS libraries.
