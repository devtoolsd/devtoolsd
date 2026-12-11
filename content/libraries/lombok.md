---
name: Project Lombok
slug: lombok
rank: 74
language: java
description: Annotation processor that generates getters, setters, constructors, builders, and more at compile time to cut Java boilerplate.
logo: https://github.com/projectlombok.png?size=96
website: https://projectlombok.org
github: projectlombok/lombok
year: 2009
pricing: free
open_source: true
license: MIT
library_type: utility
tags: [java, boilerplate, annotations, builders, codegen]
frameworks: [spring-boot, hibernate]
related_libraries: [guava, jackson]
---

Lombok plugs into the Java compiler so that annotations like `@Getter`, `@Builder`, and `@Data` produce methods without you writing them. A class with ten fields shrinks from a screen of boilerplate to ten lines.

It is hugely popular in Spring codebases. IDE plugins make the generated members visible to autocomplete.

Records, introduced in modern Java, remove much of the need for it in data classes, and some teams avoid it because it relies on compiler internals and hides what the code does. If you use it, keep annotations simple. For new Java code, records and builders written by IDE are an alternative.
