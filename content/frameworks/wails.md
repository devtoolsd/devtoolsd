---
name: Wails
slug: wails
rank: 42
language: go
description: Framework for building desktop apps with Go and a web front end, using the system web view instead of bundling a browser.
logo: https://github.com/wailsapp.png?size=96
website: https://wails.io
github: wailsapp/wails
year: 2019
pricing: free
open_source: true
license: MIT
tool_type: desktop
tags: [desktop, go, webview, cross-platform]
related_frameworks: [tauri, electron]
features:
  - "Go backend with React, Vue, Svelte, or plain JavaScript front end"
  - "Go methods callable from JavaScript with generated bindings"
  - "Small binaries using the native web view"
  - "Windows, macOS, and Linux targets"
install:
  go: "go install github.com/wailsapp/wails/v2/cmd/wails@latest"
---

Wails is to Go what Tauri is to Rust. You write backend logic in Go, build the interface with web technologies, and Wails connects them, generating JavaScript bindings so front-end code can call your Go functions directly. The output is a small native executable that uses the operating system's web view.

It suits Go developers who want to ship a desktop tool with a friendly interface, such as an internal utility or a cross-platform GUI around a CLI.

The ecosystem is smaller than Electron's and the web view differs by platform, so you must test on each. Version 3 is in development with multi-window support and other improvements. It is a good option when the rest of your stack is already Go.
