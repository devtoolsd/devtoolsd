---
name: unittest
slug: unittest
rank: 50
language: python
description: Python's built-in xUnit-style testing framework, included in the standard library with test discovery and mocking.
logo: https://upload.wikimedia.org/wikipedia/commons/c/c3/Python-logo-notext.svg
website: https://docs.python.org/3/library/unittest.html
github: python/cpython
year: 2001
pricing: free
open_source: true
license: PSF-2.0
tool_type: testing
tags: [testing, python, standard-library, xunit, mock]
related_frameworks: [pytest]
features:
  - "TestCase classes with setUp and tearDown"
  - "unittest.mock for patching and fakes"
  - "Command-line discovery with python -m unittest"
  - "Included with Python, no installation"
install:
  builtin: "python -m unittest discover"
---

unittest ships with Python and follows the xUnit pattern that JUnit made familiar: subclass `TestCase`, write methods starting with `test`, and use assertions such as `assertEqual`. Setup and teardown hooks and test discovery are included, and `unittest.mock` provides patching tools that pytest users rely on too.

Because it needs no dependencies, it is handy for libraries that want zero test requirements and for quick checks.

Most Python developers prefer pytest, with plain asserts, fixtures, and parametrization that produce shorter, clearer tests. pytest also runs unittest cases, so you can adopt it gradually. Learn unittest for reading legacy code and for the standard mock library.
