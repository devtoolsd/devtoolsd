---
name: draw.io
slug: drawio
rank: 62
website: https://www.drawio.com
description: Free diagramming tool for flowcharts, architecture diagrams, and network maps, available in the browser, as a desktop app, and in many editors.
tool_type: design
pricing: free
open_source: true
license: Apache-2.0
github: jgraph/drawio
logo: https://github.com/jgraph.png?size=96
docs_url: https://www.drawio.com/doc
categories: [diagramming]

tags: [diagrams, flowchart, architecture, offline, integrations]
platforms: [web, windows, macos, linux]
company: JGraph
languages: [javascript]
language: javascript
features:
  - Large shape libraries for AWS, Azure, Google Cloud, and UML
  - Saves to local files, Google Drive, GitHub, and more
  - Desktop app works offline
  - VS Code and Confluence integrations
  - Export to PNG, SVG, and PDF
install: |
  brew install --cask drawio
---

draw.io, also called diagrams.net, is the workhorse for cloud architecture diagrams and flowcharts. It has shape libraries for every major cloud provider, fine control over layout, and exports to PNG, SVG, and PDF. You choose where files are saved, so nothing has to go through a vendor.

The VS Code extension lets you keep `.drawio` files right in your repository, and PNG files can embed their own source for easy re-editing.

The interface looks dated compared with newer tools, and files are verbose XML that diff badly. Use Mermaid when you want text-based diagrams in docs, and draw.io when you need visual precision and polished layout.
