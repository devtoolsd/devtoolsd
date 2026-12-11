---
name: Lumen
slug: lumen
rank: 14
language: php
description: Laravel's micro-framework for fast APIs, no longer recommended by its authors in favor of Laravel itself.
logo: https://github.com/laravel.png?size=96
website: https://lumen.laravel.com
github: laravel/lumen-framework
year: 2015
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [php, micro-framework, api, laravel, legacy]
related_frameworks: [laravel, slim, symfony]
features:
  - "Slimmed-down subset of Laravel components"
  - "Routing, middleware, and Eloquent optional"
  - "Created for microservices and APIs"
install:
  composer: "composer create-project laravel/lumen my-api"
---

Lumen was released in 2015 as a stripped-down Laravel for APIs and microservices, with a faster boot by leaving out the full stack. For a while it was a sensible way to get speed while using familiar components.

As Laravel itself got faster and tools like Octane arrived, the reason for Lumen faded, and the Laravel team announced in 2022 that it would no longer recommend it for new projects. It still receives only minimal maintenance.

If you find it in an existing codebase, plan a migration to Laravel when you can. For new APIs in PHP, use Laravel or Slim.
