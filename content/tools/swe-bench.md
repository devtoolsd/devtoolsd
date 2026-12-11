---
name: SWE-bench
slug: swe-bench
rank: 56
website: https://www.swebench.com
description: Benchmark that tests whether AI agents can resolve real GitHub issues from popular Python repositories.
tool_type: testing
pricing: free
open_source: true
license: MIT
github: SWE-bench/SWE-bench
logo: https://github.com/SWE-bench.png?size=96
docs_url: https://www.swebench.com
categories: [llm-observability, testing]

tags: [benchmark, agents, coding, evals, github-issues]
platforms: [linux]
languages: [python]
language: python
features:
  - Tasks drawn from real issues and pull requests
  - Docker-based evaluation harness that runs the project's tests
  - Verified subset reviewed by human annotators
  - Public leaderboard of agent results
install: |
  pip install swebench
---

SWE-bench came out of Princeton in 2023 and gave the field a concrete way to measure coding agents. Each task is a real GitHub issue from a project like Django or scikit-learn, and the agent must produce a patch that makes the repository's hidden tests pass. Scoring is automatic and runs in Docker.

The Verified subset, curated with human annotators to remove ambiguous or broken tasks, became the number everyone quotes. It also drove much of the progress in harness design, including tools like SWE-agent.

It has limits. The tasks are all Python and many appear in model training data, which raises contamination concerns, and scores say little about greenfield development or large refactors. Treat it as one useful signal among several, not as a ranking of which tool is best for your project.
