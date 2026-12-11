---
name: Jackson
slug: jackson
rank: 78
language: java
description: High-performance JSON processor for Java, object mapping, streaming API, data binding, and a rich module ecosystem.
website: https://github.com/FasterXML/jackson
github: FasterXML/jackson-databind
year: 2009
pricing: free
open_source: true
license: Apache-2.0
library_type: serialization
tags: [json, serialization, java, rest, data-binding, spring]
frameworks: [spring-boot, quarkus, micronaut]
related_libraries: [guava]
---

Jackson is the standard JSON library for Java. Its `ObjectMapper` converts between JSON and POJOs with annotated field control (`@JsonProperty`, `@JsonIgnore`). Spring Boot auto-configures Jackson as the default HTTP message converter; Quarkus and Micronaut both support it out of the box.

Jackson is the default JSON library in Spring Boot, with support for data binding, streaming, and trees, plus modules for dates, Kotlin, and other formats like YAML and XML. Annotations such as `@JsonProperty` control naming, and unknown properties can be handled on purpose. Treat deserializing untrusted input with polymorphic types carefully, since this has caused vulnerabilities in the past.
