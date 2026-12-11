---
name: npm
slug: npm
rank: 90
website: https://www.npmjs.com
description: The default package manager for Node.js and the largest software registry in the world.
tool_type: build
pricing: free
open_source: true
license: Artistic-2.0
github: npm/cli
logo: https://github.com/npm.png?size=96
docs_url: https://docs.npmjs.com
categories: [package-managers]

tags: [javascript, packages, registry, nodejs, node-modules]
platforms: [windows, macos, linux]
company: GitHub
languages: [javascript]
language: javascript
features:
  - npm install, ci, and run scripts
  - package.json and package-lock.json
  - Workspaces for monorepos
  - Registry with millions of packages
  - Provenance and audit commands
install: |
  # included with Node.js
  npm install -g npm@latest
---

npm comes with Node.js and hosts a registry holding millions of packages. Nearly every JavaScript project starts with `npm install`, and `package.json` is the file that describes dependencies, scripts, and metadata. `npm ci` installs exactly what the lockfile says, which is what you want in CI.

The registry's scale also makes it a target. Typosquatting, compromised maintainer accounts, and self-spreading worms in 2025 showed how fragile trust in a deep dependency tree can be. Use lockfiles, enable provenance and two-factor authentication, review new dependencies, and consider settings that delay installing brand-new versions.

pnpm, Yarn, and Bun offer faster installs and stricter dependency handling. npm remains the common denominator that every tool, tutorial, and CI template understands.
