---
name: Conventional Commits
slug: conventional-commits
rank: 72
website: https://www.conventionalcommits.org
tool_type: guide
description: Specification for writing commit messages in a consistent format that tools can parse to generate changelogs and versions.
free: true
tags: [git, commits, semver, conventions, automation]
---

Conventional Commits defines a light structure: a type such as `feat` or `fix`, an optional scope, and a description, with a footer for breaking changes. A message like `fix(api): handle empty responses` tells both people and tools what changed.

Tools like semantic-release and release-please read these messages to decide version bumps and write changelogs.

The convention works only if the whole team follows it, so enforce it with commit linting. Squash-merge workflows can apply it to the pull request title instead of every commit.
