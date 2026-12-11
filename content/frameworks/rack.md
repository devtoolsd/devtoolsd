---
name: Rack
slug: rack
rank: 52
language: ruby
description: Minimal interface between Ruby web servers and frameworks, the foundation that Rails, Sinatra, and nearly every Ruby web library build on.
logo: https://github.com/rack.png?size=96
website: https://github.com/rack/rack
github: rack/rack
year: 2007
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [ruby, middleware, http, servers, interface]
related_frameworks: [rails, sinatra, hanami]
features:
  - "A call method taking an environment and returning a response"
  - "Middleware stack composition"
  - "Works with Puma, Unicorn, and Falcon"
  - "Utilities for requests and responses"
install:
  gem: "gem install rack"
---

Rack defines a tiny contract: an app is an object that responds to `call` with a status, headers, and a body. That simplicity let servers and frameworks mix and match, and gave Ruby a rich middleware ecosystem.

You rarely use it directly except for small services and middleware. Understanding it clarifies how Rails requests flow through the stack.
