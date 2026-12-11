---
name: Wireshark
slug: wireshark
rank: 62
website: https://www.wireshark.org
description: Widely used network protocol analyzer that captures packets and shows their contents in detail, supporting thousands of protocols.
tool_type: cli
pricing: free
open_source: true
license: GPL-2.0
github: wireshark/wireshark
logo: https://github.com/wireshark.png?size=96
docs_url: https://www.wireshark.org/docs
categories: [networking, security]
tags: [packet-capture, protocols, debugging, analysis, pcap]
platforms: [windows, macos, linux]
languages: [c]
language: c
features:
  - Live capture and offline analysis
  - Deep inspection of thousands of protocols
  - Powerful display filters
  - TShark command-line version
install: |
  brew install --cask wireshark
---

When logs fail to explain a network problem, Wireshark shows what actually crossed the wire. You can follow a TCP stream, see TLS handshakes, and spot retransmissions, with filters to narrow millions of packets to the few that matter.

TLS traffic is encrypted, so decrypting it requires session keys from the client. Capture only networks you are allowed to monitor. It is an excellent tool for learning how protocols really behave.
