---
name: Firebase
slug: firebase
rank: 86
website: https://firebase.google.com
description: Google's app development platform with Firestore, authentication, hosting, cloud functions, and push notifications.
tool_type: cloud
pricing: freemium
open_source: false
github: firebase/firebase-tools
logo: https://github.com/firebase.png?size=96
docs_url: https://firebase.google.com/docs
categories: [backend-as-a-service]

tags: [baas, firestore, auth, mobile, google, realtime]
platforms: [web]
company: Google
features:
  - Firestore and Realtime Database
  - Authentication with many providers
  - Hosting, Cloud Functions, and Cloud Storage
  - Cloud Messaging for push notifications
  - SDKs for web, iOS, Android, Flutter, and Unity
install: |
  npm install -g firebase-tools
---

Firebase gave mobile and web developers a backend without writing a server. Firestore stores data and syncs it to clients, Authentication handles sign-in with Google, Apple, or email, Cloud Messaging sends push notifications, and Hosting serves your front end. SDKs for iOS, Android, web, and Flutter make setup quick.

It is the default backend for many Flutter apps and prototypes, and sits inside the wider Google Cloud platform, so you can grow into Cloud Functions and BigQuery.

Its NoSQL data model forces you to design around queries, and costs can surprise you when read counts balloon. Moving off it later is harder than leaving a Postgres-based service. Supabase is the main open-source alternative.
