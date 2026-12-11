---
name: GoogleTest
slug: googletest
rank: 80
language: cpp
description: Google's C++ testing and mocking framework, with assertions, parameterized tests, death tests, and GoogleMock.
logo: https://github.com/google.png?size=96
website: https://google.github.io/googletest
github: google/googletest
year: 2008
pricing: free
open_source: true
license: BSD-3-Clause
library_type: testing
tags: [testing, cpp, mocking, unit-tests, google]
frameworks: []
related_libraries: [boost]
---

GoogleTest is the default unit testing framework for C++ projects. You write `TEST(Suite, Name)` blocks, use `EXPECT_EQ` and `ASSERT_TRUE`, and run a generated binary. Fixtures, parameterized tests, and death tests that check for crashes are all supported, and GoogleMock adds mocking.

It integrates with CMake, Bazel, and most IDEs, and test discovery in editors like CLion and Visual Studio understands it.

Catch2 and doctest are lighter, header-friendly alternatives with a more expressive syntax. GoogleTest's ubiquity and tooling support make it the safe pick for large, long-lived codebases.
