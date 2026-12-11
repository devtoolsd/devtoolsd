---
name: Appwrite
slug: appwrite
rank: 50
website: https://appwrite.io
description: Open-source backend platform with databases, authentication, storage, functions, and messaging, deployable on your own servers.
tool_type: cloud
pricing: freemium
open_source: true
license: BSD-3-Clause
github: appwrite/appwrite
logo: https://github.com/appwrite.png?size=96
docs_url: https://appwrite.io/docs
categories: [backend-as-a-service]

tags: [baas, self-hosted, auth, storage, functions, docker]
platforms: [web, linux]
languages: [php]
language: php
features:
  - Databases, auth, storage, and realtime APIs
  - Serverless functions in many languages
  - SDKs for web, mobile, and server
  - Self-host with Docker or use Appwrite Cloud
install: |
  docker run -it --rm -v /var/run/docker.sock:/var/run/docker.sock --entrypoint="install" appwrite/appwrite
---

Appwrite is a backend you can host yourself. It provides user management, a document database, file storage, serverless functions, and messaging behind a unified API and client SDKs for most platforms. A web console manages projects and settings.

It appeals to teams that want a Firebase-like experience while controlling where data lives, and the whole stack runs in Docker containers. Appwrite Cloud offers hosting if you prefer not to operate it.

Its database model is document-oriented rather than relational, which suits some apps and not others. Supabase is the stronger pick if you want SQL. Appwrite is attractive when you value broad SDK support and a simple self-hosting story.
