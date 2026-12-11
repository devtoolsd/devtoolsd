---
name: Mermaid
slug: mermaid
rank: 80
website: https://mermaid.js.org
description: Text-based diagramming language that renders flowcharts, sequence diagrams, and more from Markdown-like code, supported natively by GitHub.
tool_type: design
pricing: free
open_source: true
license: MIT
github: mermaid-js/mermaid
logo: https://github.com/mermaid-js.png?size=96
docs_url: https://mermaid.js.org/intro
categories: [diagramming, documentation]

tags: [diagrams, markdown, flowchart, sequence, docs-as-code]
platforms: [web]
languages: [typescript]
language: typescript
features:
  - Flowcharts, sequence diagrams, ER diagrams, Gantt charts, and more
  - Diagrams live in text, so they diff and review like code
  - Rendered natively in GitHub, GitLab, and Notion
  - Live editor and CLI for exporting images
install: |
  npm install mermaid
---

Mermaid lets you describe a diagram in a few lines of text and renders it as a picture. A block fenced with `mermaid` in a GitHub README or pull request turns into a flowchart or sequence diagram without any image files. Since the source is text, changes show up in diffs and the diagram stays current as the code changes.

It supports many diagram types, including state machines, class diagrams, entity relationships, and timelines, and it is built into GitLab, Notion, Obsidian, and many documentation generators. Coding agents like it too, because they can write and read the syntax easily.

Layout is automatic, so you have limited control over exactly how a complex diagram looks. For polished or highly customized visuals, draw.io or Figma are better. For quick, maintainable diagrams in docs, Mermaid is the usual answer.
