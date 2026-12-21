---
name: DbSchema
slug: dbschema
rank: 45
website: https://dbschema.com
description: Desktop database design tool that turns a live database into ER diagrams and generates the migration SQL for schema changes.
tool_type: design
pricing: freemium
open_source: false
logo: https://dbschema.com/logo.svg
docs_url: https://dbschema.com/documentation/
categories: [database-tools]

tags: [database-design, er-diagram, data-modeling, schema-synchronization, sql]
platforms: [windows, macos, linux]
features:
  - Reverse-engineers an existing database into ER diagrams
  - Visual schema design, with virtual foreign keys where the database has none
  - Schema comparison and synchronization, with the migration SQL shown before it runs
  - Design model saved as a file that can live in Git
  - Interactive HTML5 schema documentation
  - SQL editor, visual query builder, data editor and random data generator
install: |
  brew install --cask dbschema
---

DbSchema connects to a live database and draws its tables and relations as an ER diagram, or lets you design a new schema from scratch and work on it offline. The design is saved as a model file, so it can sit in Git next to the application code. When the model changes, DbSchema compares it with a database and shows the migration SQL before anything is applied. It connects to 100+ SQL and NoSQL databases, including PostgreSQL, MySQL, SQL Server, Oracle, SQLite and MongoDB, and runs on Windows, macOS and Linux.

Pick it when the schema itself is the thing you work on: modeling a new database, documenting an existing one for a team, or reviewing schema changes before they reach production. The free Community edition covers database connections, diagrams and the SQL editor; model files, Git, schema comparison and documentation need Pro, and logical and conceptual modeling needs Architect. If you only want a quick query client for one database, a lighter SQL client will do.
