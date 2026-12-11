---
name: Hugo
slug: hugo
rank: 74
language: go
description: Very fast static site generator written in Go, shipped as a single binary, and the engine behind this directory.
logo: https://github.com/gohugoio.png?size=96
website: https://gohugo.io
github: gohugoio/hugo
year: 2013
pricing: free
open_source: true
license: Apache-2.0
tool_type: web
tags: [static-site, blog, go, markdown, templates]
related_frameworks: [eleventy, jekyll, astro]
features:
  - "Builds thousands of pages in seconds"
  - "Single binary with no dependencies"
  - "Go templates, shortcodes, and content types"
  - "Built-in image processing, taxonomies, and multilingual support"
install:
  brew: "brew install hugo"
---

Hugo builds a typical site in well under a second, even with thousands of pages, because it is a compiled Go program that uses all your cores. Install one binary, run `hugo server`, and edit Markdown with live reload. There is no node_modules folder to install.

It includes image processing, taxonomies, multilingual sites, and a flexible content model, and its Go templating is powerful if somewhat quirky. This directory is built with it, using layouts and data files rather than a database.

The template language is the usual complaint, with error messages that can confuse newcomers. Themes vary in quality. If you want a fast, stable generator for docs, blogs, or large content sites and prefer not to depend on npm, Hugo is hard to beat.
