---
name: VSCodium
slug: vscodium
rank: 46
website: https://vscodium.com
description: Community-built binaries of VS Code without Microsoft's telemetry and branding, using the Open VSX extension marketplace.
tool_type: editor
pricing: free
open_source: true
license: MIT
github: VSCodium/vscodium
logo: https://github.com/VSCodium.png?size=96
docs_url: https://github.com/VSCodium/vscodium/blob/master/docs
categories: [editors-ides]

tags: [vscode, open-source, telemetry-free, open-vsx]
platforms: [windows, macos, linux]
languages: [typescript]
language: typescript
features:
  - Same editor as VS Code from the MIT-licensed source
  - Telemetry disabled and Microsoft branding removed
  - Extensions from the Open VSX registry
  - Packages for all major platforms
install: |
  brew install --cask vscodium
---

VS Code's source is MIT-licensed, but the binaries Microsoft distributes include proprietary branding, telemetry, and terms. VSCodium builds the open code on its own, so you get an editor that behaves the same without the tracking and with a plain license.

The catch is the marketplace. Microsoft's extension store is restricted to its own products, so VSCodium uses Open VSX, which is smaller. Some Microsoft extensions, such as Remote SSH, Pylance, and the C# Dev Kit, are not available.

It is a good fit if you care about telemetry or need a fully open stack. Several AI editors, including Cursor and Windsurf, rely on Open VSX for similar reasons.
