---
name: authentik
slug: authentik
rank: 44
website: https://goauthentik.io
description: Open-source identity provider with single sign-on, OAuth2, OIDC, SAML, LDAP, and flexible flows, popular for homelabs and small companies.
tool_type: security
pricing: freemium
open_source: true
license: MIT
github: goauthentik/authentik
logo: https://github.com/goauthentik.png?size=96
docs_url: https://docs.goauthentik.io
categories: [security]
tags: [sso, identity, oidc, saml, self-hosted]
platforms: [linux]
languages: [python, typescript]
language: python
features:
  - SSO for OIDC, SAML, and proxy-protected apps
  - Customizable login and enrollment flows
  - LDAP and SCIM support
  - Docker Compose and Kubernetes deployment
install: |
  docker compose up -d
---

authentik is friendlier than Keycloak for people who want a modern interface and flexible login flows. It centralizes authentication for apps you host, adding single sign-on and multi-factor prompts in front of services that lack their own.

It is lighter to run than larger enterprise suites, though less proven in giant deployments. Back up its database carefully, since losing your identity provider locks you out of everything.
