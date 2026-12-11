---
name: Logback
slug: logback
rank: 56
language: java
description: Mature logging framework for Java, the successor to Log4j 1 and native implementation of SLF4J, used as the default in Spring Boot.
logo: https://github.com/qos-ch.png?size=96
website: https://logback.qos.ch
github: qos-ch/logback
year: 2006
pricing: free
open_source: true
license: EPL-1.0 OR LGPL-2.1
library_type: logging
tags: [logging, slf4j, java, spring-boot, appenders]
frameworks: [spring-boot]
related_libraries: [slf4j]
---

Logback offers configurable appenders, rolling files, and structured JSON encoders. Spring Boot configures it by default, and most developers only touch its XML file.

Log4j 2 is the other major choice. Keep the logging stack consistent across dependencies to avoid conflicting bindings.
