---
name: curl
slug: curl
rank: 96
website: https://curl.se
description: The ubiquitous command-line tool and library for transferring data with URLs, supporting HTTP and dozens of other protocols.
tool_type: cli
pricing: free
open_source: true
license: curl
github: curl/curl
logo: https://github.com/curl.png?size=96
docs_url: https://curl.se/docs
categories: [cli-utilities, api-tools]

tags: [http, cli, libcurl, networking, c]
platforms: [windows, macos, linux]
languages: [c]
language: c
features:
  - HTTP, HTTPS, FTP, SMTP, and many other protocols
  - Headers, authentication, cookies, and proxies
  - libcurl is embedded in countless applications
  - Included in macOS, Linux, and Windows
install: |
  brew install curl
---

curl is probably on every device you own. Daniel Stenberg started it in 1996, and it is both a command-line tool and libcurl, a library that sits inside cars, game consoles, phones, and most programming languages' HTTP stacks. If you copy a request from your browser's network panel, "Copy as cURL" gives you a working command.

It supports HTTP/1.1, HTTP/2, and HTTP/3, TLS, many authentication schemes, and a long list of other protocols. Options like `-v` for verbose output and `-w` for timing information make it a useful debugging tool.

For friendlier output and JSON handling, HTTPie and Bruno are nicer, but curl is the one you can count on being installed. The project is a remarkable example of long-term maintenance by a small team.
