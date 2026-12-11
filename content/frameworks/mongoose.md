---
name: Mongoose
slug: mongoose
rank: 64
language: javascript
description: Object modeling library for MongoDB and Node.js that adds schemas, validation, middleware, and a query API.
logo: https://github.com/Automattic.png?size=96
website: https://mongoosejs.com
github: Automattic/mongoose
year: 2010
pricing: free
open_source: true
license: MIT
tool_type: data
tags: [odm, mongodb, nodejs, schemas, validation]
related_frameworks: [express, nestjs, prisma]
features:
  - "Schemas with types, defaults, and validators"
  - "Middleware hooks and virtual fields"
  - "Population of references between documents"
  - "TypeScript support"
install:
  npm: "npm install mongoose"
---

MongoDB is schemaless, but most applications still want structure. Mongoose lets you define a schema, create models from it, and get validation, defaults, and hooks before data reaches the database. Queries return documents you can call methods on, and `populate` follows references, similar to a join.

It is the standard in the MERN and MEAN stacks and has a huge body of tutorials behind it.

Its abstractions can hide what MongoDB is doing, and population is not as efficient as a real join, so understand the underlying queries. For TypeScript-first teams, the official MongoDB driver or Prisma are alternatives, but Mongoose remains the quickest way to be productive with Mongo in Node.
