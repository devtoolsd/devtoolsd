---
name: Claude Code
slug: claude-code
rank: 98
website: https://claude.com/product/claude-code
description: Anthropic's agentic coding tool that lives in your terminal, reads your codebase, edits files, and runs commands on your behalf.
tool_type: ai
pricing: paid
open_source: false
github: anthropics/claude-code
logo: https://github.com/anthropics.png?size=96
docs_url: https://docs.claude.com/en/docs/claude-code/overview
categories: [ai-coding-agents, cli-utilities]

tags: [agent, terminal, anthropic, mcp, skills, hooks, subagents]
platforms: [macos, linux, windows]
company: Anthropic
features:
  - Plans, edits, and tests across many files from a single prompt
  - CLAUDE.md memory files that carry project conventions between sessions
  - Slash commands, subagents, hooks, and skills for repeatable workflows
  - Connects to external tools through the Model Context Protocol
  - Per-action permission prompts, plus modes that loosen or tighten them
  - Runs headless in CI and scripts, and ships as an editor extension too
install: |
  npm install -g @anthropic-ai/claude-code
  # or the native installer
  curl -fsSL https://claude.ai/install.sh | bash
---

Claude Code is a coding agent you talk to from the terminal. You describe a task, it searches the repo, proposes a plan, edits files, runs your tests, and asks before doing anything risky. It feels less like autocomplete and more like pairing with someone who can actually run the code. The same agent loop also runs inside VS Code, JetBrains IDEs, a desktop app, and the browser.

What makes it stick is the surrounding machinery. A CLAUDE.md file in your repo tells it how you build, test, and name things. Hooks run your own scripts before or after tool calls, skills package up procedures it can load on demand, and subagents take on side jobs without cluttering the main conversation. Most of the other tools on this page borrowed at least one of those ideas.

It is not cheap if you lean on it all day, and it is not open source, so you cannot patch the agent itself. Pick it if you want the most polished harness around Anthropic's models and you are comfortable reviewing diffs. If you want to swap in other model providers, look at OpenCode or Goose instead.
