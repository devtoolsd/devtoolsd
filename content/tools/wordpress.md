---
name: WordPress
slug: wordpress
rank: 80
website: https://wordpress.org
description: The open-source CMS behind a large portion of the web, extensible through plugins, themes, and the block editor.
tool_type: platform
pricing: free
open_source: true
license: GPL-2.0-or-later
github: WordPress/WordPress
logo: https://github.com/WordPress.png?size=96
docs_url: https://developer.wordpress.org
categories: [cms]

tags: [cms, php, blogging, plugins, themes, gutenberg]
platforms: [web, linux]
languages: [php]
language: php
features:
  - Block editor for composing pages
  - Tens of thousands of plugins and themes
  - REST API for headless use
  - Runs on common PHP and MySQL hosting
  - WooCommerce for online stores
install: |
  # most hosts offer one-click installs; locally, try wp-env or Docker
---

WordPress powers somewhere around four in ten websites, from personal blogs to news sites and online stores through WooCommerce. A standard install needs only PHP and a database, and the plugin and theme ecosystem is enormous, which is why so many agencies build on it.

For developers, modern WordPress offers a block editor built on React, a REST API for headless setups, and a theme system that now supports full-site editing. The community also produces strong tooling for local development.

Security depends on keeping plugins updated, since most vulnerabilities come from them. Governance has also been unsettled lately, with a public dispute between Automattic and WP Engine in 2024. For content sites handled by non-technical editors, it remains hard to beat on convenience.
