---
name: MergeLock
slug: mergelock
rank: 20
website: https://darkvectorcognition.ai/mergelock/?utm_source=devtools.directory&utm_medium=referral&utm_campaign=mergelock_20261231
description: Checks GitHub pull requests for weakened tests and changes that disable continuous integration checks.
tool_type: testing
pricing: freemium
open_source: false
logo: https://mergelock.darkvectorcognition.ai/icon.png?v=2
categories: [testing, code-quality]
tags: [code-review, pull-requests, github, ci, testing]
platforms: [web]
company: Dark Vector Cognition
features:
  - Review changes to test assertions and CI checks
  - Check a proposed change before opening a pull request
---

A pull request can pass all its tests because the change also removed the assertion that would have caught the bug. MergeLock checks the diff for changes like that and reports the result on the GitHub pull request.

Use it when changes to tests and CI configuration travel with the code they check. It cannot tell you whether your tests cover the right behavior. The GitHub App is free on public repositories. Starter includes 25 lifetime private checks on one repository. Paid plans are available for larger private workloads.
