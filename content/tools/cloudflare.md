---
name: Cloudflare
slug: cloudflare
rank: 90
website: https://www.cloudflare.com
description: Global network offering CDN, DNS, DDoS protection, and a developer platform with Workers, R2, D1, and Pages.
tool_type: cloud
pricing: freemium
open_source: false
docs_url: https://developers.cloudflare.com
categories: [cloud-platforms]

tags: [cdn, dns, edge, workers, r2, security]
platforms: [web]
company: Cloudflare
features:
  - Free CDN, DNS, and TLS for websites
  - Workers run JavaScript, TypeScript, and WebAssembly at the edge
  - R2 object storage without egress fees
  - D1 SQLite database, KV, Queues, and Durable Objects
  - Workers AI and Pages
---

Most developers meet Cloudflare through its free DNS and CDN, which sits in front of a huge share of the web. Behind that are DDoS protection, a web application firewall, and tools for zero-trust access that replace VPNs in many companies.

The developer platform is what made it interesting to programmers. Workers run your code on V8 isolates in hundreds of locations with very fast cold starts, R2 stores objects without charging for egress, and D1, KV, Queues, and Durable Objects cover data and coordination. You can build a full application without touching a traditional server.

The runtime is not Node, so some libraries need adjustments, and the platform has its own limits and quirks. The free tier is generous. It is a strong choice for edge-heavy, globally distributed apps and for hosting static sites cheaply.
