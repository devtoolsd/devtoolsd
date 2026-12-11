---
name: Let's Encrypt
slug: lets-encrypt
rank: 80
website: https://letsencrypt.org
description: Free, automated, nonprofit certificate authority that issues TLS certificates through the ACME protocol.
tool_type: security
pricing: free
open_source: true
license: MPL-2.0
github: letsencrypt/boulder
logo: https://github.com/letsencrypt.png?size=96
docs_url: https://letsencrypt.org/docs
categories: [security, networking]

tags: [tls, https, certificates, acme, nonprofit]
platforms: [web]
company: ISRG
languages: [go]
language: go
features:
  - Free domain-validated certificates
  - ACME automation with Certbot, Caddy, and many clients
  - Short-lived certificates renewed automatically
  - Run by the Internet Security Research Group
install: |
  brew install certbot
---

Let's Encrypt changed the web by making HTTPS free and automatic. Its certificates are issued through the ACME protocol, so a client on your server proves it controls a domain and receives a certificate within seconds. Certbot, Caddy, Traefik, and most hosting platforms handle renewal for you.

The nonprofit Internet Security Research Group runs it, and its software, Boulder, is open source. It secures a huge fraction of websites.

Certificates are valid for a short period and renew automatically, with the industry moving toward even shorter lifetimes, so automation is not optional. Wildcard certificates need DNS validation. If you manage your own servers, learn how renewal works before the first expiry surprises you.
