---
name: Syft
slug: syft
rank: 44
website: https://github.com/anchore/syft
description: Generates a software bill of materials from container images and file systems, paired with Grype for vulnerability scanning.
tool_type: security
pricing: free
open_source: true
license: Apache-2.0
github: anchore/syft
logo: https://github.com/anchore.png?size=96
docs_url: https://github.com/anchore/syft#readme
categories: [security, containers]
tags: [sbom, supply-chain, containers, cyclonedx, spdx]
platforms: [linux, macos, windows]
company: Anchore
languages: [go]
language: go
features:
  - Catalogs packages across many ecosystems
  - Outputs SPDX and CycloneDX SBOMs
  - Scans images, directories, and archives
  - Works with Grype to find vulnerabilities
install: |
  brew install syft
---

An SBOM lists what is inside your software, and regulations and customers increasingly ask for one. Syft inspects an image or folder and writes the inventory in standard formats, which tools like Grype and Dependency-Track can analyze for known vulnerabilities.

Accuracy depends on what is detectable, so statically linked binaries can hide components. Trivy also generates SBOMs, so use whichever fits your pipeline.
