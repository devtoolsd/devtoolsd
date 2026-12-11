---
name: Clean Architecture
slug: clean-architecture
rank: 62
website: https://www.pearson.com/en-us/subject-catalog/p/clean-architecture-a-craftsmans-guide-to-software-structure-and-design/P200000009528
author: Robert C. Martin
year: 2017
description: A guide to structuring software around dependency rules so that business logic stays independent of frameworks and databases.
free: false
tags: [architecture, solid, dependencies, layers, design]
categories: [software-architecture]
---

Clean Architecture argues that the core business rules should not depend on databases, web frameworks, or user interfaces. Dependencies point inward, and details such as storage and delivery mechanisms are plug-ins. It restates the SOLID principles and gives guidance on component cohesion and coupling.

The diagram of concentric circles became widely copied in tutorials.

Strict application of the layers can produce a lot of indirection, especially in small projects. Take the central lesson, keep your domain logic testable and independent of infrastructure, and apply the structure in proportion to your problem.
