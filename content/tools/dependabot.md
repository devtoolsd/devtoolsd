---
name: Dependabot
slug: dependabot
rank: 72
website: https://docs.github.com/en/code-security/dependabot
description: GitHub's built-in service that alerts you to vulnerable dependencies and opens pull requests to update them.
tool_type: security
pricing: free
open_source: false
docs_url: https://docs.github.com/en/code-security/dependabot
categories: [package-managers, security]

tags: [dependencies, security-updates, github, automation, vulnerabilities]
platforms: [web]
company: GitHub
features:
  - Security alerts based on the GitHub Advisory Database
  - Automatic security update pull requests
  - Version updates configured in dependabot.yml
  - Grouped updates to cut PR noise
---

Dependabot is the easy way to keep dependencies current on GitHub. Turn on alerts and it warns you when a package you use has a known vulnerability, turn on security updates and it opens a PR with the fix, and add a `dependabot.yml` file for regular version bumps.

It is free, built in, and needs almost no setup, which is a good reason to enable it on every repository. Grouped updates reduce the stream of tiny PRs.

It offers less control than Renovate, and supports fewer ecosystems out of the box. Whatever tool you choose, it only helps if you have tests that tell you whether an update broke something. Merging dependency PRs blindly shifts risk instead of removing it.
