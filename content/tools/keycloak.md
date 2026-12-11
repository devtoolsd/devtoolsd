---
name: Keycloak
slug: keycloak
rank: 72
website: https://www.keycloak.org
description: Open-source identity and access management with single sign-on, OpenID Connect, SAML, and user federation.
tool_type: security
pricing: free
open_source: true
license: Apache-2.0
github: keycloak/keycloak
logo: https://github.com/keycloak.png?size=96
docs_url: https://www.keycloak.org/documentation
categories: [security]

tags: [sso, oidc, saml, iam, cncf, java]
platforms: [linux, macos, windows]
company: Red Hat
languages: [java]
language: java
features:
  - OpenID Connect, OAuth 2.0, and SAML 2.0
  - User federation with LDAP and Active Directory
  - Social login and multi-factor authentication
  - Realms, roles, and fine-grained authorization
  - Admin console and REST API
install: |
  docker run -p 8080:8080 -e KC_BOOTSTRAP_ADMIN_USERNAME=admin -e KC_BOOTSTRAP_ADMIN_PASSWORD=admin quay.io/keycloak/keycloak start-dev
---

Keycloak is the open-source choice when you need your own identity provider. It handles login, registration, password reset, multi-factor authentication, and single sign-on for many applications through OpenID Connect and SAML. It can federate with LDAP or Active Directory and offers social login.

It is a CNCF project that Red Hat sponsors, and it is the base of commercial products. Themes and custom extensions give flexibility.

It is a Java application with a lot of configuration surface, and upgrades need care. Hosted services like Auth0 and Clerk are far easier to start with, while Keycloak makes sense for regulated industries or when you want to avoid per-user pricing.
