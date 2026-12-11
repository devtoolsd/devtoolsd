---
name: pip
slug: pip
rank: 80
website: https://pip.pypa.io
description: The standard Python package installer, bundled with Python and used to install packages from PyPI.
tool_type: build
pricing: free
open_source: true
license: MIT
github: pypa/pip
logo: https://github.com/pypa.png?size=96
docs_url: https://pip.pypa.io/en/stable
categories: [package-managers]

tags: [python, packages, pypi, requirements]
platforms: [windows, macos, linux]
languages: [python]
language: python
features:
  - Installs from PyPI, Git, and local paths
  - requirements.txt for pinned dependencies
  - Works inside virtual environments
  - Included with modern Python
install: |
  python -m pip install --upgrade pip
---

pip is how Python packages get installed. `pip install requests` downloads the package from PyPI along with its dependencies, and `requirements.txt` files describe an environment for others to reproduce. It ships with Python, so it is on nearly every machine.

It has weaknesses. It does not create virtual environments, has no native lockfile, and its dependency resolver can be slow. Always use a virtual environment, because installing globally leads to version conflicts and system breakage on Linux distributions.

Newer tools like uv, Poetry, and PDM build on the same standards and fix those gaps. Even so, pip's behavior underlies all of them, and knowing it helps you debug problems in any Python setup.
