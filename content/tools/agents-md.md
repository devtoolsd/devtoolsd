---
name: AGENTS.md
slug: agents-md
rank: 80
website: https://agents.md
description: A plain Markdown file that gives coding agents project instructions, adopted by tens of thousands of repositories.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: agentsmd/agents.md
logo: https://github.com/agentsmd.png?size=96
categories: [ai-standards, documentation]

tags: [standard, agents, markdown, openai, conventions]
platforms: [web]
company: Agentic AI Foundation
features:
  - One predictable file name that many agents read
  - Free-form Markdown for build steps, tests, and conventions
  - Nested files for monorepos, with the closest one winning
  - Supported by Codex, Cursor, Copilot, Amp, Jules, and more
---

AGENTS.md is a README for machines. You drop a Markdown file in your repo that says how to build, how to run tests, what style rules matter, and what to avoid, and compatible coding agents read it before they start. There is no schema, just headings and bullet points you write for a colleague who is new to the codebase.

OpenAI helped start the format and contributed it to the Agentic AI Foundation in December 2025. Before that, each tool had its own file, such as CLAUDE.md or Cursor rules, and teams ended up duplicating instructions. A shared name means one file can serve several agents, and many tools now read it or let you symlink their own file to it.

Good AGENTS.md files are short and specific. Commands that actually work beat long essays about philosophy, and a stale file does more harm than none at all.
