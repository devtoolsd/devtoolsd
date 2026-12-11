---
name: htmx
slug: htmx
rank: 78
language: javascript
description: Library that lets you make AJAX requests, swap page fragments, and use WebSockets with HTML attributes, no JavaScript framework needed.
logo: https://github.com/bigskysoftware.png?size=96
website: https://htmx.org
github: bigskysoftware/htmx
year: 2020
pricing: free
open_source: true
license: 0BSD
tool_type: web
tags: [html, hypermedia, ajax, server-rendered, lightweight]
related_frameworks: [alpinejs, rails, django, laravel]
features:
  - "hx-get, hx-post, and friends issue requests from any element"
  - "Server responds with HTML fragments that swap into the page"
  - "Out-of-band swaps, polling, and server-sent events"
  - "About 14 KB with no dependencies"
install:
  cdn: "<script src=\"https://unpkg.com/htmx.org@2.0.4\"></script>"
---

htmx extends HTML so that any element can issue an HTTP request and put the response into the page. A button with `hx-post="/like"` and `hx-target="#count"` updates a counter without any client-side code. The server keeps rendering HTML, and the browser keeps being a hypermedia client.

That approach struck a nerve with developers tired of heavy JavaScript stacks, and it pairs with whichever backend you like, including Django, Rails, Go templates, and ASP.NET. Carson Gross created it as the successor to intercooler.js.

It works best for content sites and CRUD applications. Highly interactive interfaces, such as drawing tools or real-time editors, still benefit from client-side frameworks. The design asks you to think in terms of partial HTML responses, which is a different mindset from building a JSON API.
