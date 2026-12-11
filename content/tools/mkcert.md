---
name: mkcert
slug: mkcert
rank: 50
website: https://github.com/FiloSottile/mkcert
description: Simple tool for creating locally trusted development certificates with no configuration.
tool_type: security
pricing: free
open_source: true
license: BSD-3-Clause
github: FiloSottile/mkcert
docs_url: https://github.com/FiloSottile/mkcert#readme
categories: [security, networking]

tags: [tls, https, local, certificates, development]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Creates a local certificate authority trusted by your system and browsers
  - One command makes certificates for localhost and custom domains
  - No OpenSSL knowledge needed
  - Works for Node, Python, and any server
install: |
  brew install mkcert
  mkcert -install
---

Developing against HTTPS locally used to mean wrestling with OpenSSL and clicking through browser warnings. mkcert installs a small certificate authority in your system trust store, then `mkcert localhost 127.0.0.1` makes a certificate that browsers accept without complaint.

It is useful for testing secure cookies, service workers, and APIs that require HTTPS, and for custom local domains.

Keep the generated root key private, since anyone with it could impersonate sites on your machine. It is meant strictly for development, never production. Filippo Valsorda, a cryptographer who maintains Go's crypto packages, wrote it.
