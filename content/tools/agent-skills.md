---
name: Agent Skills
slug: agent-skills
rank: 72
website: https://agentskills.io
description: Open format for packaging instructions, scripts, and resources into folders that agents load on demand.
tool_type: ai
pricing: free
open_source: true
github: agentskills/agentskills
logo: https://github.com/agentskills.png?size=96
categories: [ai-standards, mcp]

tags: [standard, skills, agents, anthropic, SKILL.md]
platforms: [web]
company: Agentic AI Foundation
features:
  - A skill is a folder with a SKILL.md file and optional scripts
  - Agents read only a short description until a skill is needed
  - Works across many agent platforms
  - Anthropic donated the specification to the Agentic AI Foundation in October 2026
---

Agent Skills are a lightweight way to teach an agent a procedure. A skill is a folder containing a SKILL.md file with a name and description, plus any scripts, templates, or reference files it needs. The agent sees only the short description at first and loads the details when the task calls for it, so a library of skills does not bloat the context window.

Anthropic introduced the idea with Claude and donated the specification to the Agentic AI Foundation in October 2026, and a long list of agent platforms now support it. Skills sit alongside MCP: MCP connects an agent to systems, while skills tell it how to do a job well.

Typical skills cover things like filling out a specific form, following your release checklist, or using a company design system. They are easy to write, easy to review in git, and portable between tools that support the format.
