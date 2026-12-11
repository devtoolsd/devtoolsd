---
name: gorilla/mux
slug: gorilla-mux
rank: 50
language: go
description: Request router and dispatcher for Go that matches URLs by path, method, host, and headers, and extracts variables.
logo: https://github.com/gorilla.png?size=96
website: https://github.com/gorilla/mux
github: gorilla/mux
year: 2012
pricing: free
open_source: true
license: BSD-3-Clause
library_type: http
tags: [router, http, go, middleware, rest]
frameworks: []
related_libraries: []
---

Gorilla mux was the standard router for many Go services before Go 1.22 added pattern matching with methods and path variables to the standard library. The project was archived in 2022 and later revived by new maintainers.

For new code, try the standard `net/http` mux or Chi first. Existing mux-based services remain fine to keep running.
