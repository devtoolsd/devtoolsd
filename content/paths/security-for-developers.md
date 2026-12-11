---
name: Security for Developers
slug: security-for-developers
rank: 78
description: Practical application security habits, from the OWASP basics to scanning, secrets, and TLS.
language: python
level: beginner
duration: "~2 months"
tags: [security, owasp, secrets, scanning, appsec]
steps:
  - type: resource
    slug: owasp-top-ten
    note: Learn the most common web vulnerabilities and how they happen.
  - type: resource
    slug: owasp-cheat-sheets
    note: Concrete guidance for authentication, input handling, and more.
  - type: tool
    slug: burp-suite
    note: See your app the way an attacker does, using the free Web Security Academy labs.
  - type: tool
    slug: gitleaks
    note: Stop secrets from reaching your repository.
  - type: tool
    slug: trivy
    note: Scan dependencies and container images for known vulnerabilities.
  - type: tool
    slug: sops
    note: Keep encrypted configuration in Git.
  - type: tool
    slug: lets-encrypt
    note: Understand certificates and automate renewal.
  - type: tool
    slug: keycloak
    note: See how a real identity provider handles login and tokens.
---

Most security failures come from ordinary mistakes: unvalidated input, leaked keys, missing access checks, outdated dependencies. This path teaches you to recognize those patterns and puts a few automated checks in your pipeline so they get caught early.

Pair reading with doing. Run a deliberately vulnerable app in a lab, try attacks with Burp Suite, then fix the problems and write tests. Security knowledge sticks when you have broken something yourself.

Treat the AI tools you use as part of your attack surface too. Agents with shell access and MCP servers with broad permissions deserve the same least-privilege thinking as any other credential.
