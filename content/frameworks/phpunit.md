---
name: PHPUnit
slug: phpunit
rank: 70
language: php
description: The standard unit testing framework for PHP, with assertions, data providers, mocks, and code coverage reports.
website: https://phpunit.de
github: sebastianbergmann/phpunit
year: 2004
pricing: free
open_source: true
license: BSD-3-Clause
tool_type: testing
tags: [testing, php, unit-tests, mocking, coverage]
related_frameworks: [pest, laravel, symfony]
features:
  - "Test classes with assertions and data providers"
  - "Mock objects built in"
  - "Code coverage via Xdebug or PCOV"
  - "Used by Laravel, Symfony, and nearly every PHP project"
install:
  composer: "composer require --dev phpunit/phpunit"
---

PHPUnit is to PHP what JUnit is to Java. Sebastian Bergmann created it, and nearly every PHP framework and library uses it for tests. You write classes that extend `TestCase`, call assertions, and run `vendor/bin/phpunit`.

Data providers run one test with many inputs, mock objects stand in for collaborators, and coverage reports show which lines your tests touch. Laravel and Symfony both build testing helpers on top of it.

The syntax is verbose compared to newer tools, which is why Pest, built on top of PHPUnit, has become popular. Since Pest uses PHPUnit underneath, learning one helps with the other.
