---
name: Mailpit
slug: mailpit
rank: 40
website: https://mailpit.axllent.org
description: Local SMTP server and web interface that catches outgoing email during development so you can inspect it without sending anything.
tool_type: devops
pricing: free
open_source: true
license: MIT
github: axllent/mailpit
docs_url: https://mailpit.axllent.org/docs
categories: [dev-environments, testing]
tags: [email, smtp, testing, development, go]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Catches mail on port 1025 and shows it in a browser
  - HTML preview, link checking, and spam score
  - REST API for tests
  - Single binary, also available as a Docker image
install: |
  brew install mailpit
---

During development you do not want to email real customers. Point your app's SMTP settings at Mailpit, and every message appears in a web inbox with its HTML, headers, and attachments, so you can check templates and links.

It replaces the older MailHog, which is no longer maintained, and fits nicely into a Docker Compose file. Its API lets automated tests assert that an email was sent with the right content.
