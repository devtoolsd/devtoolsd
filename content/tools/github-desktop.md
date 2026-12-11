---
name: GitHub Desktop
slug: github-desktop
rank: 50
website: https://desktop.github.com
description: Free graphical Git client from GitHub, aimed at beginners and everyday workflows on macOS and Windows.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: desktop/desktop
logo: https://github.com/desktop.png?size=96
categories: [version-control]

tags: [git, gui, github, electron, beginners]
platforms: [macos, windows]
company: GitHub
languages: [typescript]
language: typescript
features:
  - Visual diff, staging, and commit history
  - One-click clone, branch, and pull request creation
  - Partial commits by line
  - Open the repository in your editor or terminal
install: |
  brew install --cask github
---

GitHub Desktop makes the common Git tasks approachable. You see changed files, tick the lines you want to commit, write a message, and push. Branch switching, pull request creation, and conflict warnings are a click away, and it opens your editor on the files that need attention.

It is free, open source, and built with Electron. It works with repositories hosted anywhere, though the integrations lean toward GitHub.

It deliberately leaves out advanced features such as interactive rebase and complex history editing, which is the reason power users outgrow it. For those, lazygit, Fork, or the Git command line are better matches. For students and designers who need version control without ceremony, it is a good starting point.
