---
name: AgentCollusion Runtime
slug: agentcollusion-runtime
rank: 20
website: https://agentcollusion.ai/service/runtime
description: Run local tasks across AI agents and verify the signed receipts for their handoffs.
tool_type: runtime
pricing: free
open_source: true
license: MIT
github: agentcollusion/runtime
logo: https://agentcollusion.ai/agentcollusion-mark.png
docs_url: https://github.com/agentcollusion/runtime#readme
categories:
  - agent-tools
  - cli-utilities
tags:
  - multi-agent
  - nodejs
  - audit
language: javascript
features:
  - Task delegation between local processes
  - Signed receipts and audit exports
  - CLI and JavaScript SDK
featured: false
---

AgentCollusion Runtime coordinates tasks between agents on one machine. In the Node.js demo, a coordinator asks a writer to draft release notes and checks the result. Run `npm run demo` after installing the dependencies to inspect the Markdown file, signed receipt and audit log.

Use the beta to test which tasks an agent can delegate and to verify what another agent delivered. Permissions apply to the runtime API. If you need to restrict what a provider CLI can read or execute outside that API, you will need a separate sandbox.
