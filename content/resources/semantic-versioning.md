---
name: Semantic Versioning
slug: semantic-versioning
rank: 78
website: https://semver.org
tool_type: guide
description: Specification for version numbers in the form MAJOR.MINOR.PATCH, where each part communicates the kind of change.
free: true
tags: [versioning, releases, packages, conventions]
---

Semantic Versioning says that you increase the major version for incompatible changes, the minor for backward-compatible features, and the patch for backward-compatible fixes. Package managers rely on this to decide which upgrades are safe, through ranges like `^1.2.3`.

Tom Preston-Werner wrote the spec, and it is used by npm, Cargo, and most ecosystems.

In practice, authors disagree about what counts as breaking, and a bug fix can break someone who relied on the bug. Treat version ranges as a hint and keep a lockfile and tests to catch surprises.
