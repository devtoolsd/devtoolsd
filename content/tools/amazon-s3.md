---
name: Amazon S3
slug: amazon-s3
rank: 80
website: https://aws.amazon.com/s3
description: Object storage service from AWS that became the standard API for storing files, backups, and data lake contents at any scale.
tool_type: cloud
pricing: paid
open_source: false
docs_url: https://docs.aws.amazon.com/s3
categories: [cloud-platforms]
tags: [storage, object-storage, aws, s3-api, backups]
platforms: [web]
company: Amazon
features:
  - Buckets of objects with very high durability
  - Storage classes from hot to archival
  - Versioning, lifecycle rules, and event notifications
  - An API copied by many other storage services
---

S3 launched in 2006 and turned storage into an API call. Upload an object, get it back by key, and let AWS worry about replication and disks. Static websites, application uploads, log archives, machine learning datasets, and backups all end up in buckets.

Its API is so influential that Cloudflare R2, Backblaze B2, and MinIO-style systems advertise S3 compatibility. Costs come from requests and data transfer as much as storage, and misconfigured public buckets have caused many leaks, so block public access by default and use presigned URLs for sharing.
