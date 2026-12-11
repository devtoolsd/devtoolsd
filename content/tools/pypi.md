---
name: PyPI
slug: pypi
rank: 74
website: https://pypi.org
description: The Python Package Index, the official repository for Python libraries, installed from by pip and uv and run by the Python Software Foundation.
tool_type: platform
pricing: free
open_source: true
license: Apache-2.0
github: pypi/warehouse
logo: https://github.com/pypi.png?size=96
docs_url: https://docs.pypi.org
categories: [package-managers]
tags: [python, registry, packages, psf, supply-chain]
platforms: [web]
company: Python Software Foundation
languages: [python]
language: python
features:
  - Hundreds of thousands of projects
  - Trusted publishing from GitHub Actions without tokens
  - Attestations and two-factor requirements
  - Mirrors and private index support through other tools
---

PyPI is where `pip install` and `uv add` fetch code. Every package you use passes through it, which makes its security a community concern. The PSF has added mandatory two-factor authentication, trusted publishing so CI can release without long-lived tokens, and package attestations.

Typosquatting and malicious uploads still happen, so pin dependencies and review what you add. The registry runs on donated infrastructure and funding, so supporting the PSF helps keep it healthy.
