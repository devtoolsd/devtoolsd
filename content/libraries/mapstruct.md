---
name: MapStruct
slug: mapstruct
rank: 48
language: java
description: Annotation processor that generates type-safe mappers between Java beans, such as entities and DTOs, at compile time.
logo: https://github.com/mapstruct.png?size=96
website: https://mapstruct.org
github: mapstruct/mapstruct
year: 2013
pricing: free
open_source: true
license: Apache-2.0
library_type: utility
tags: [mapping, dto, annotation-processing, java, codegen]
frameworks: [spring-boot]
related_libraries: [lombok]
---

You define an interface describing a mapping, and MapStruct generates the implementation as plain Java code. It is fast because there is no reflection, and mistakes show up at compile time.

It works with Lombok if you order the processors correctly. It saves a lot of repetitive getter and setter code in layered applications.
