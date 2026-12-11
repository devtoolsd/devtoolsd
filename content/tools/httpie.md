---
name: HTTPie
slug: httpie
rank: 64
website: https://httpie.io
description: Human-friendly command-line HTTP client with intuitive syntax, formatted and colored output, and JSON support.
tool_type: api
pricing: freemium
open_source: true
license: BSD-3-Clause
github: httpie/cli
logo: https://github.com/httpie.png?size=96
docs_url: https://httpie.io/docs/cli
categories: [cli-utilities, api-tools]

tags: [http, cli, api, json, python]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Simple syntax like http POST example.org name=John
  - Colorized, formatted response output
  - Sessions, authentication, and downloads
  - Plugins and a web and desktop app
install: |
  brew install httpie
---

HTTPie makes sending a request read like a sentence. `http POST api.example.com/users name=Ada age:=36` builds a JSON body, sets the headers, and prints a colorized, formatted response. The syntax avoids the quoting headaches of curl.

It supports sessions, authentication plugins, and downloads, and the company also offers a web and desktop app.

It is slower to start than curl because it is written in Python, and it is not installed by default, so scripts should still use curl. For interactive exploration of an API from the terminal, it is delightful.
