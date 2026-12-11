---
name: Livewire
slug: livewire
rank: 62
language: php
description: Full-stack framework for Laravel that builds dynamic interfaces using PHP classes and Blade templates, with little JavaScript.
logo: https://github.com/livewire.png?size=96
website: https://livewire.laravel.com
github: livewire/livewire
year: 2019
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [laravel, php, full-stack, blade, reactive]
related_frameworks: [laravel, inertia, alpinejs]
features:
  - "Components are PHP classes with Blade views"
  - "Server-driven updates over AJAX"
  - "Pairs with Alpine.js for client-side touches"
  - "Wire directives such as wire:model and wire:click"
install:
  composer: "composer require livewire/livewire"
---

Livewire lets Laravel developers build reactive interfaces without leaving PHP. A component class holds state and methods, a Blade view renders it, and attributes like `wire:click` call methods on the server and update only the changed parts of the page.

It removes the need for an API layer and a separate front-end build for many applications, and it works hand in hand with Alpine.js for instant client-side behavior. Laravel's starter kits include it.

Every interaction involves a network round trip, so very interactive or offline-capable apps are better served by Inertia or a full JavaScript framework. For admin panels, dashboards, and CRUD, it is a fast way to build.
