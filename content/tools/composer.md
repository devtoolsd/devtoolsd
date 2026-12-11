---
name: Composer
slug: composer
rank: 78
website: https://getcomposer.org
description: Dependency manager for PHP that installs libraries from Packagist and generates an autoloader.
tool_type: build
pricing: free
open_source: true
license: MIT
github: composer/composer
logo: https://github.com/composer.png?size=96
docs_url: https://getcomposer.org/doc
categories: [package-managers]

tags: [php, packages, packagist, autoload, laravel]
platforms: [windows, macos, linux]
languages: [php]
language: php
features:
  - composer.json declares requirements
  - composer.lock pins exact versions
  - PSR-4 autoloading
  - Scripts and plugins
install: |
  brew install composer
---

Composer changed PHP from a language of copy-pasted files into one with a real package ecosystem. You list dependencies in `composer.json`, run `composer install`, and it downloads them from Packagist and generates an autoloader that follows the PSR-4 standard. Laravel, Symfony, and nearly every modern PHP project rely on it.

The lockfile keeps installs reproducible, and scripts hooks let you run tasks after install or update. Private repositories are supported through configuration.

It is a mature, stable tool, and day-to-day use rarely surprises. Run `composer audit` to check for known vulnerabilities, and commit your lockfile for applications.
