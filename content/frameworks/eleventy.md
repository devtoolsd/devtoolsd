---
name: Eleventy
slug: eleventy
rank: 52
language: javascript
description: Simple, flexible static site generator that works with many template languages and ships zero client-side JavaScript by default.
logo: https://github.com/11ty.png?size=96
website: https://www.11ty.dev
github: 11ty/buildawesome
year: 2018
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [static-site, blog, templates, javascript, minimal]
related_frameworks: [astro, hugo, jekyll]
features:
  - "Markdown, Nunjucks, Liquid, and more in one project"
  - "Data cascade merges content and metadata"
  - "No framework runtime in the output"
  - "Fast builds and a plugin system"
install:
  npm: "npx @11ty/eleventy"
---

Eleventy, often called 11ty, takes a pile of templates and content files and produces plain HTML. It does not force a front-end framework or a particular templating language, so you can mix Markdown, Nunjucks, Liquid, and JavaScript templates in one project.

Its data cascade is a neat way to attach information to pages from folders, front matter, and global files, and the output includes no JavaScript unless you add it. It is popular for personal sites, blogs, and documentation by developers who value simplicity.

The GitHub repository now carries the name buildawesome, so you may see that in links, but the project and site are still called Eleventy. There is little built in beyond the basics, so you assemble your own conventions, which some teams love and others find tiring. Astro covers similar ground with a richer component model. For small, durable sites, Eleventy is a reliable choice.
