---
name: Novu
slug: novu
rank: 40
website: https://novu.co
description: Open-source notification infrastructure that unifies email, SMS, push, in-app, and chat messages behind one API and workflow editor.
tool_type: platform
pricing: freemium
open_source: true
license: MIT
github: novuhq/novu
logo: https://github.com/novuhq.png?size=96
docs_url: https://docs.novu.co
categories: [api-tools, workflow-automation]
tags: [notifications, email, push, in-app, workflows]
platforms: [web]
company: Novu
languages: [typescript]
language: typescript
features:
  - Workflows that fan out to multiple channels
  - In-app notification inbox component
  - User preferences and digest rules
  - Self-hostable or cloud
install: |
  npx novu init
---

Notifications get complicated quickly: which channel, how often, what if the user opted out. Novu centralizes that logic. You trigger a workflow with an event, and it decides what to send over email, SMS, push, or an in-app inbox.

Product teams can edit templates without a deployment, and developers embed a ready-made inbox in the interface. It adds another service to your stack, so consider whether a simple email integration is enough for your product.
