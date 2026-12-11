---
name: ZITADEL
slug: zitadel
rank: 36
website: https://zitadel.com
description: Open-source identity management platform with multi-tenancy, OIDC, SAML, passkeys, and an audit-focused event-sourced design.
tool_type: security
pricing: freemium
open_source: true
license: AGPL-3.0
github: zitadel/zitadel
logo: https://github.com/zitadel.png?size=96
docs_url: https://zitadel.com/docs
categories: [security]
tags: [identity, sso, multi-tenant, oidc, go]
platforms: [linux]
languages: [go]
language: go
features:
  - Organizations and multi-tenancy for B2B apps
  - OIDC, OAuth2, SAML, and passkeys
  - Complete audit trail from event sourcing
  - Hosted cloud or self-hosted
install: |
  docker run -p 8080:8080 ghcr.io/zitadel/zitadel start-from-init
---

ZITADEL targets software vendors who need customer identity with separate organizations, delegated administration, and an audit log. Everything is stored as events, which gives a full history of changes.

It is written in Go and runs as a single binary with a Postgres database. The AGPL license matters if you modify it. It competes with Keycloak, Auth0, and WorkOS for B2B login.
