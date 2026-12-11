---
name: Zensical
slug: zensical
rank: 44
website: https://zensical.org
description: Static site generator for technical documentation from the creators of Material for MkDocs, designed as its modern successor.
tool_type: build
pricing: free
open_source: true
license: MIT
github: zensical/zensical
logo: https://github.com/zensical.png?size=96
docs_url: https://zensical.org/docs
categories: [documentation]

tags: [docs, static-site, markdown, mkdocs, material]
platforms: [macos, linux, windows]
languages: [rust, python]
language: python
features:
  - Reads existing mkdocs.yml configuration
  - Fast builds with a new core
  - Modern theme inherited from Material for MkDocs
  - Open source under MIT
install: |
  pip install zensical
---

Zensical is where the team behind Material for MkDocs is putting its effort now. The new tool can read an existing `mkdocs.yml` and keeps the familiar look, with a rewritten core aimed at faster builds and a broader set of features. The older Material project has moved into maintenance as part of that transition.

If you run a documentation site on MkDocs Material, you can try Zensical alongside it using your current configuration. The team also sells paid services and offers support for projects that depend on it.

It is young, and some plugins from the MkDocs ecosystem may not work yet. For new documentation projects, compare it with Docusaurus, Starlight, and VitePress and decide based on the features and language you prefer.
