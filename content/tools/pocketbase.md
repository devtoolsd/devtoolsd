---
name: PocketBase
slug: pocketbase
rank: 62
website: https://pocketbase.io
description: Single-file Go backend with an embedded SQLite database, authentication, file storage, and an admin dashboard.
tool_type: cloud
pricing: free
open_source: true
license: MIT
github: pocketbase/pocketbase
logo: https://github.com/pocketbase.png?size=96
docs_url: https://pocketbase.io/docs
categories: [backend-as-a-service]

tags: [baas, sqlite, go, self-hosted, realtime, single-binary]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - One executable with a SQLite database
  - Realtime subscriptions and REST API
  - Built-in auth with OAuth2 and email
  - Admin UI for managing collections
  - Extendable as a Go library or with JavaScript hooks
install: |
  # download the binary from pocketbase.io then run
  ./pocketbase serve
---

PocketBase is a backend in a single file. Download the executable, run `serve`, and you get a SQLite database, an admin dashboard, authentication, file uploads, and a realtime API. It is perfect for prototypes, small apps, and internal tools, and costs almost nothing to host.

You can extend it with JavaScript hooks or embed it in your own Go application to add custom routes and logic. Backups mean copying files.

SQLite on a single server limits horizontal scaling, and the project is still before version 1.0, so breaking changes can occur. For apps with modest traffic, that simplicity is a feature. Many developers use it for hobby projects and then never need anything more.
