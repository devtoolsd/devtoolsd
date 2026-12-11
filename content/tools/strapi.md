---
name: Strapi
slug: strapi
rank: 72
website: https://strapi.io
description: Open-source headless CMS built on Node.js that generates REST and GraphQL APIs from content types you define in an admin panel.
tool_type: platform
pricing: freemium
open_source: true
license: MIT
github: strapi/strapi
logo: https://github.com/strapi.png?size=96
docs_url: https://docs.strapi.io
categories: [cms]

tags: [headless-cms, nodejs, api, self-hosted, content]
platforms: [web, linux, macos, windows]
languages: [typescript]
language: typescript
features:
  - Visual content-type builder
  - Automatic REST and GraphQL APIs
  - Roles, permissions, and media library
  - Plugins and a customizable admin panel
  - Self-hosted or Strapi Cloud
install: |
  npx create-strapi@latest
---

Strapi is a content management system without a front end. You model your content in a visual editor, such as articles with authors and tags, and it exposes REST and GraphQL APIs that any website or app can consume. Editors get an admin panel with roles and a media library.

It is self-hosted and open source, so you control data and deployment, and a managed cloud is available. It pairs naturally with Next.js, Nuxt, and Astro front ends.

You maintain the server, database, and upgrades, and the admin panel customizations can get complicated. Hosted services like Sanity and Contentful reduce that burden, and Payload offers a code-first alternative. Strapi is a solid middle ground for teams that want ownership with a friendly editing interface.
