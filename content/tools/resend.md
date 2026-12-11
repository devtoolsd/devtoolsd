---
name: Resend
slug: resend
rank: 60
website: https://resend.com
description: Email API for developers with a clean SDK and React Email components for building templates in JSX.
tool_type: api
pricing: freemium
open_source: false
github: resend/resend-node
logo: https://github.com/resend.png?size=96
docs_url: https://resend.com/docs
categories: [api-tools]

tags: [email, api, transactional, react-email, deliverability]
platforms: [web]
company: Resend
languages: [typescript]
language: typescript
features:
  - Send transactional email with one API call
  - React Email for building templates with components
  - Domain verification, webhooks, and analytics
  - SDKs for Node, Python, Go, and more
install: |
  npm install resend
---

Resend wants sending email to feel like using a modern API. You verify a domain, grab a key, and call `resend.emails.send` with a React component as the body. React Email, an open-source library from the same team, offers components that render to HTML that behaves in Gmail and Outlook.

Dashboards show delivery, bounces, and complaints, and webhooks report events back to your app. A free tier covers early projects.

It is younger than SendGrid, Postmark, or Amazon SES, and deliverability depends on your domain setup regardless of provider. Set up SPF, DKIM, and DMARC properly. For new TypeScript projects wanting a pleasant developer experience, it is a popular pick.
