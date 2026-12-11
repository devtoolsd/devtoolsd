---
name: Hack
slug: hack
rank: 26
description: Gradually typed PHP dialect from Meta, adds static typing, generics, and modern language features to PHP.
website: https://hacklang.org
github: facebook/hhvm
year: 2014
paradigm: [oop, functional, imperative]
typing: gradual
compilation: jit
tags: [web, backend, php, meta, typed]
---

Hack was developed at Facebook to bring static typing to a PHP codebase with hundreds of millions of lines. It runs on HHVM and adds generics, nullable types, lambdas, and async/await to PHP's model. The gradual type system allows incremental migration of existing PHP code.

Hack is open source, but in practice it is used almost exclusively at Meta, since HHVM dropped support for plain PHP in 2019. It offers features like async functions and a strong type system that PHP developers later saw reflected in PHP 8. Most developers only need to know its history.
