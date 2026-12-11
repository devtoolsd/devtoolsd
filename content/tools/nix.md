---
name: Nix
slug: nix
rank: 64
website: https://nixos.org
description: Purely functional package manager and build system that makes environments reproducible down to the exact dependency hashes.
tool_type: build
pricing: free
open_source: true
license: LGPL-2.1
github: NixOS/nix
logo: https://github.com/NixOS.png?size=96
docs_url: https://nix.dev
categories: [package-managers, dev-environments]

tags: [reproducible, functional, nixos, flakes, devshell]
platforms: [linux, macos]
languages: [cpp, nix]
language: nix
features:
  - Packages stored by hash, so versions never conflict
  - Declarative development shells with nix develop
  - Flakes for pinned, composable configurations
  - NixOS applies the same idea to whole operating systems
  - Nixpkgs, one of the largest package collections
install: |
  # see nixos.org/download or the Determinate installer
---

Nix treats software builds as pure functions. Every package is built in isolation and stored in a path derived from a hash of all its inputs, so two versions never collide and rolling back is trivial. A `flake.nix` file can pin your toolchain so everyone on the team, and your CI, gets the identical environment.

For developers, `nix develop` or tools like devenv and direnv provide per-project shells with exactly the compilers and libraries you declared. Nixpkgs is huge, and NixOS extends the model to an entire operating system.

The learning curve is steep. The Nix language is unusual, error messages can be cryptic, and documentation has historically been scattered. People who invest in it tend to become devoted, while others bounce off. Try it on a side project before betting a team on it.
