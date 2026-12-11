---
name: Bruno
slug: bruno
rank: 66
website: https://www.usebruno.com
description: Offline-first, Git-friendly API client that stores collections as plain text files in your repository.
tool_type: api
pricing: freemium
open_source: true
license: MIT
github: usebruno/bruno
logo: https://github.com/usebruno.png?size=96
docs_url: https://docs.usebruno.com
categories: [api-tools]

tags: [api, rest, graphql, git, offline, markup]
platforms: [windows, macos, linux]
languages: [javascript]
language: javascript
features:
  - Collections saved as .bru files in a folder
  - No account or cloud required
  - Scripting, assertions, and environments
  - CLI for running collections in CI
install: |
  brew install --cask bruno
---

Bruno stores each request as a file in a readable markup format, so your API collection sits in the same Git repository as the code and shows up in diffs and pull requests. There is no account, no cloud sync, and no vendor holding your data hostage.

It supports REST, GraphQL, and gRPC, with scripting, tests, and environments. A CLI runs collections in CI pipelines, which helps keep API checks next to the code that implements them.

Its feature set is smaller than Postman's, and team features such as shared documentation rely on paid editions. For developers who like working with plain files, it quickly became a favorite.
