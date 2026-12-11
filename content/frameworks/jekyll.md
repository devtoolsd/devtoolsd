---
name: Jekyll
slug: jekyll
rank: 52
language: ruby
description: Ruby-based static site generator that powers GitHub Pages, turning Markdown and Liquid templates into a website.
logo: https://github.com/jekyll.png?size=96
website: https://jekyllrb.com
github: jekyll/jekyll
year: 2008
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [static-site, blog, ruby, github-pages, liquid]
related_frameworks: [hugo, eleventy]
features:
  - "Markdown posts with front matter"
  - "Liquid templates and layouts"
  - "Plugins and themes distributed as gems"
  - "Built-in support on GitHub Pages"
install:
  gem: "gem install jekyll bundler"
---

Jekyll was the tool that made static blogs fashionable. Write posts in Markdown, apply a layout written in Liquid, run `jekyll build`, and push the output to a web host. GitHub built Pages around it, so a repository with a Jekyll site can publish itself for free.

It is simple, stable, and well documented, and thousands of themes exist. The workflow of a plain text blog in Git started here.

Builds are slower than Hugo's or Eleventy's, and managing a Ruby environment adds friction for people outside the Ruby world. Newer generators have taken over mindshare, though many existing sites keep running happily. Choose it if you want the simplest path to GitHub Pages.
