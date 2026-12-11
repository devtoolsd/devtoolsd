---
name: Minitest
slug: minitest
rank: 44
language: ruby
description: Small, fast testing library bundled with Ruby, supporting both xUnit-style tests and RSpec-like specs.
logo: https://github.com/minitest.png?size=96
website: https://github.com/minitest/minitest
github: minitest/minitest
year: 2007
pricing: free
open_source: true
license: MIT
tool_type: testing
tags: [testing, ruby, rails, standard-library, specs]
related_frameworks: [rspec]
features:
  - "Test classes and spec syntax in one library"
  - "Mocks and benchmarks included"
  - "Default framework for Rails"
  - "Small codebase that is easy to read"
install:
  gem: "gem install minitest"
---

Minitest is Ruby's lightweight test library, shipped with the language and used by default in new Rails applications. You can write xUnit-style test classes or a `describe` and `it` spec syntax, and it includes simple mocks and benchmarking.

Its codebase is small enough to read in one sitting, which people value when debugging a failing test.

RSpec offers a richer DSL and more third-party extensions, and it dominates in many Ruby shops, while Minitest wins on speed and simplicity. Rails fixtures and parallel testing integrate well with it. Both are fine, and the choice is largely about team taste.
