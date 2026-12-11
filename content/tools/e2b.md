---
name: E2B
slug: e2b
rank: 50
website: https://e2b.dev
description: Open-source cloud sandboxes that let AI agents run untrusted code safely in isolated virtual machines.
tool_type: ai
pricing: freemium
open_source: true
license: Apache-2.0
github: e2b-dev/E2B
logo: https://github.com/e2b-dev.png?size=96
docs_url: https://e2b.dev/docs
categories: [agent-tools]

tags: [sandbox, agents, code-execution, microvm, security]
platforms: [web]
languages: [typescript, python]
language: typescript
features:
  - Fast-starting isolated sandboxes controlled through an SDK
  - Run code, shell commands, and file operations
  - Custom templates for the environment you need
  - Python and JavaScript SDKs
install: |
  pip install e2b-code-interpreter
---

If an agent writes code, someone has to run it somewhere safe. E2B provides sandboxes that start quickly, behave like small Linux machines, and can be driven from a few lines of Python or JavaScript. You upload files, execute commands, and read results without touching your own servers.

It is used for code interpreter features, data analysis agents, and evaluation harnesses that must run untrusted programs. Templates let you pre-install the tools your agent needs.

You can use the hosted service or self-host the open-source infrastructure. Similar ideas exist in Modal sandboxes and Daytona, so compare startup time, pricing, and isolation guarantees for your use case.
