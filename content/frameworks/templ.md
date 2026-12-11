---
name: templ
slug: templ
rank: 48
language: go
description: Language for writing HTML templates in Go that compile to type-checked Go code, with editor support and good fit for HTMX.
logo: https://github.com/a-h.png?size=96
website: https://templ.guide
github: a-h/templ
year: 2021
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [go, templates, html, htmx, type-safe]
related_frameworks: [htmx, gin, echo]
features:
  - "Components compiled to Go functions"
  - "Compile-time errors for template mistakes"
  - "Language server and editor plugins"
  - "Works with any Go HTTP router"
install:
  go: "go install github.com/a-h/templ/cmd/templ@latest"
---

Go's built-in templates check nothing until runtime. templ gives you a JSX-like syntax that compiles to Go, so a missing variable becomes a build error and components compose like functions.

It pairs naturally with HTMX for server-rendered interfaces without JavaScript frameworks. It requires an extra generate step in your build.
