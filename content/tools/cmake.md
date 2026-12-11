---
name: CMake
slug: cmake
rank: 82
website: https://cmake.org
description: Cross-platform build system generator for C and C++ that produces Makefiles, Ninja files, or Visual Studio projects.
tool_type: build
pricing: free
open_source: true
license: BSD-3-Clause
github: Kitware/CMake
logo: https://github.com/Kitware.png?size=96
docs_url: https://cmake.org/cmake/help/latest
categories: [build-tools]

tags: [c, cpp, build, cross-platform, generator]
platforms: [windows, macos, linux]
company: Kitware
languages: [cpp]
language: cpp
features:
  - Describes builds in CMakeLists.txt
  - Generates Ninja, Make, Xcode, and Visual Studio projects
  - find_package and FetchContent for dependencies
  - CTest and CPack for testing and packaging
install: |
  brew install cmake
---

CMake does not build code itself. It generates the build files for whichever system you choose, such as Ninja, Makefiles, or a Visual Studio solution, from a single description in `CMakeLists.txt`. That portability made it the closest thing C and C++ have to a standard project format.

Its scripting language is awkward and the older style of writing CMake is notorious, but modern practice with targets and properties is much cleaner. Package managers like vcpkg and Conan integrate with it, and most editors understand its output.

It is the right choice for cross-platform native code. Newer projects sometimes pick Meson or Bazel, yet when a C++ library says it supports CMake, adopting it is almost always easy.
