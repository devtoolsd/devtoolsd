---
name: SLF4J
slug: slf4j
rank: 62
language: java
description: Logging facade for Java that lets libraries log without choosing an implementation, typically paired with Logback or Log4j 2.
website: https://www.slf4j.org
github: qos-ch/slf4j
year: 2005
pricing: free
open_source: true
license: MIT
library_type: logging
tags: [logging, java, facade, logback, log4j]
frameworks: [spring-boot, quarkus, micronaut]
related_libraries: [guava]
---

SLF4J, the Simple Logging Facade for Java, defines a common API such as `logger.info("Order {} placed", id)`, and lets the application choose the backend at deployment time. That means libraries can log without forcing a particular logging framework on their users.

Spring Boot uses it with Logback by default, and bridges exist for Log4j and java.util.logging so mixed dependencies end up in one place.

Version mismatches between the API and the binding are a classic source of warnings at startup. The log4shell vulnerability in Log4j 2 in 2021 reminded teams to keep logging dependencies patched.
