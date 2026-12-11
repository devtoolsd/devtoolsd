---
name: Inertia.js
slug: inertia
rank: 56
language: php
description: Lets you build single-page apps with React, Vue, or Svelte while keeping server-side routing and controllers, with no separate API.
logo: https://github.com/inertiajs.png?size=96
website: https://laravel.com/inertia
github: inertiajs/inertia
year: 2019
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [spa, laravel, rails, react, vue, svelte, monolith]
related_frameworks: [livewire, laravel, rails, react]
features:
  - "Controllers return pages with props"
  - "Client-side navigation without full reloads"
  - "Adapters for Laravel, Rails, Django, and others"
  - "Works with React, Vue, and Svelte"
install:
  npm: "npm install @inertiajs/react"
---

Inertia is a thin layer between your server framework and a JavaScript front end. A controller returns `Inertia::render('Users/Index', ['users' => $users])`, and the page component receives `users` as props. Navigation happens without full reloads, yet you keep your server's routing, validation, and authentication.

It removes the need to build and version a JSON API for your own front end, which saves a lot of ceremony in monolithic applications. Laravel and Rails communities embraced it, and official adapters cover other servers.

It is designed for apps where the server and client live together. If you need a public API for mobile apps too, you will still build one. It hits a sweet spot for teams that want modern UI with classic backend productivity.
