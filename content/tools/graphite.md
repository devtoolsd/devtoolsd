---
name: Graphite
slug: graphite
rank: 48
website: https://graphite.com
description: Code review platform and CLI built around stacked pull requests, so large changes ship as small reviewable pieces.
tool_type: devops
pricing: freemium
open_source: false
docs_url: https://graphite.dev/docs
categories: [version-control, ai-code-review]

tags: [pull-requests, stacking, code-review, github, cli]
platforms: [web, macos, linux]
company: Graphite
features:
  - gt CLI for creating and syncing stacks of branches
  - Review dashboard focused on stacks
  - Merge queue that understands stacked changes
  - AI-assisted review comments
---

Graphite makes stacked pull requests practical. Instead of one giant PR or a pile of branches you have to rebase by hand, you create a chain of small changes, each building on the previous one, and the `gt` CLI keeps them in sync when something earlier changes. Reviewers see small diffs, and you keep working without waiting for approval.

The web dashboard organizes reviews around those stacks, and a merge queue lands them in order. It works on top of GitHub, so your repository stays where it is.

Stacking is a habit shift, and it pays off most on teams that ship many changes per day. If your PRs are already small and quick to review, the benefit shrinks. Jujutsu offers a similar flow at the version control layer, without a hosted product.
