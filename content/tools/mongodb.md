---
name: MongoDB
slug: mongodb
rank: 90
website: https://www.mongodb.com
description: The most popular document database, storing flexible JSON-like documents, with a managed cloud called Atlas.
tool_type: database
pricing: freemium
open_source: false
license: SSPL-1.0
github: mongodb/mongo
logo: https://github.com/mongodb.png?size=96
docs_url: https://www.mongodb.com/docs
categories: [databases]

tags: [nosql, document, json, atlas, mean, mern]
platforms: [linux, macos, windows]
company: MongoDB
languages: [cpp]
language: cpp
features:
  - Documents with nested fields and arrays
  - Aggregation pipeline for transformations and analytics
  - Replica sets and sharding
  - Atlas managed cloud with search and vector search
install: |
  brew tap mongodb/brew
  brew install mongodb-community
---

MongoDB stores data as BSON documents, which map naturally to objects in JavaScript and other languages. There is no fixed schema, so early development moves quickly, and the aggregation pipeline lets you transform and analyze data inside the database. It anchors the MEAN and MERN stacks.

Atlas, the managed service, adds full-text search and vector search, which makes it a one-stop option for many AI applications. Replica sets give you high availability, and sharding scales horizontally.

Flexible schemas shift responsibility to the application, and unstructured data can turn messy at scale, so many teams define validation rules or use an ODM like Mongoose. The server is licensed under SSPL, which is source-available but not OSI-approved. If your data is relational, Postgres is often the better default.
