---
name: semantic-release
slug: semantic-release
rank: 50
website: https://semantic-release.gitbook.io
description: Automates versioning, changelogs, and package publishing from commit messages written in a conventional format.
tool_type: devops
pricing: free
open_source: true
license: MIT
github: semantic-release/semantic-release
logo: https://github.com/semantic-release.png?size=96
docs_url: https://semantic-release.gitbook.io
categories: [ci-cd]

tags: [versioning, changelog, npm, conventional-commits, automation]
platforms: [linux, macos, windows]
languages: [javascript]
language: javascript
features:
  - Determines the next version from commit types
  - Generates changelogs and GitHub releases
  - Plugin system for npm, Docker, and more
  - Runs in CI after tests pass
install: |
  npm install --save-dev semantic-release
---

semantic-release removes humans from the version number. It reads your commit messages, decides whether the next release is a patch, minor, or major according to the Conventional Commits convention, publishes the package, tags the repo, and writes release notes. Nobody argues about what number comes next.

It is most common in npm projects but works for any language through plugins. It runs in CI after your tests pass, so a merge to main can result in a published release minutes later.

It demands discipline. If contributors do not write commits in the expected format, releases will be wrong or missing, and you will need commit linting to enforce it. Teams that prefer curated release notes sometimes choose Changesets or release-please instead.
