---
name: Jujutsu
slug: jujutsu
rank: 52
website: https://docs.jj-vcs.dev
description: Git-compatible version control system that treats the working copy as a commit and makes rebasing and conflict handling much gentler.
tool_type: cli
pricing: free
open_source: true
license: Apache-2.0
github: jj-vcs/jj
logo: https://github.com/jj-vcs.png?size=96
docs_url: https://docs.jj-vcs.dev/latest
categories: [version-control]

tags: [vcs, git-compatible, rust, rebase, google]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - Working copy is automatically recorded as a commit
  - Automatic rebasing of descendants when you edit history
  - Conflicts are stored in commits instead of blocking you
  - Uses Git repositories as its backend
  - Operation log with undo for any command
install: |
  brew install jj
---

Jujutsu, usually typed as `jj`, rethinks the Git workflow while staying compatible with it. There is no staging area. Your working copy is always a commit that updates as you edit, and when you change an earlier commit, everything after it is rebased automatically. Conflicts are recorded in the commits and resolved when you are ready, rather than stopping you mid-operation.

It stores data in a normal Git repository, so you can use it on top of GitHub and teammates need not know. The operation log makes every command undoable, which removes much of the fear that comes with history editing.

It is written in Rust and started as a side project by a Google engineer before becoming a team effort. The ecosystem is small compared with Git's, and some tools do not understand its model. Many people who try it find it hard to go back.
