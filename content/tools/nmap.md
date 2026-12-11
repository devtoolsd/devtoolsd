---
name: Nmap
slug: nmap
rank: 60
website: https://nmap.org
description: Network scanner for discovering hosts, open ports, and services, with a scripting engine for deeper checks.
tool_type: security
pricing: free
open_source: true
github: nmap/nmap
logo: https://github.com/nmap.png?size=96
docs_url: https://nmap.org/docs.html
categories: [security, networking]
tags: [network-scanning, ports, security-audit, scripting, reconnaissance]
platforms: [linux, macos, windows]
languages: [cpp]
language: cpp
features:
  - Host discovery and port scanning
  - Service and operating system detection
  - Nmap Scripting Engine with hundreds of scripts
  - Zenmap graphical interface
install: |
  brew install nmap
---

Nmap has been the standard network exploration tool since 1997. It tells you which machines respond on a network and which ports they have open, and its scripts can probe for specific services and configuration issues.

Developers use it to check what their own servers expose and to debug firewall rules. Scan only networks you own or have permission to test, since unauthorized scanning can be illegal or violate acceptable-use policies.
