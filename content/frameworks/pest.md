---
name: Pest
slug: pest
rank: 56
language: php
description: Elegant PHP testing framework built on PHPUnit, with a concise functional syntax, architecture tests, and parallel runs.
logo: https://github.com/pestphp.png?size=96
website: https://pestphp.com
github: pestphp/pest
year: 2020
pricing: free
open_source: true
license: MIT
tool_type: testing
tags: [testing, php, laravel, phpunit, expressive]
related_frameworks: [phpunit, laravel]
features:
  - "Tests written as it('...', function () { ... })"
  - "Expectation API such as expect($x)->toBe(3)"
  - "Architecture tests that enforce code structure"
  - "Parallel execution and type coverage"
install:
  composer: "composer require pestphp/pest --dev --with-all-dependencies"
---

Pest keeps what is good about PHPUnit, its engine and ecosystem, and replaces the ceremony. A test is a short `it()` or `test()` call with a closure, and expectations chain naturally, so a file of tests reads like a list of behaviors.

Features like architecture tests, which assert that controllers never call the database directly, and parallel runs make it more than syntax sugar. Laravel's default skeleton now includes it as an option.

Because it sits on PHPUnit, existing tests keep working. The functional style does not suit everyone, and some editors take a moment to support new features. Most Laravel teams that try it adopt it.
