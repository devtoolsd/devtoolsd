---
name: Stripe
slug: stripe
rank: 92
website: https://stripe.com
description: Payments platform with APIs for online payments, subscriptions, invoicing, and marketplaces, known for developer experience.
tool_type: api
pricing: paid
open_source: false
github: stripe/stripe-cli
logo: https://github.com/stripe.png?size=96
docs_url: https://docs.stripe.com
categories: [api-tools]

tags: [payments, billing, subscriptions, api, webhooks]
platforms: [web]
company: Stripe
features:
  - Checkout, Payment Elements, and Payment Links
  - Subscriptions and usage-based billing
  - Test mode with fake cards and webhooks
  - Stripe CLI for local webhook forwarding
  - SDKs for most languages and an MCP server
install: |
  brew install stripe/stripe-cli/stripe
---

Stripe set the bar for payment APIs. Clear documentation, copyable examples, and a test mode with fake card numbers let you take a real payment on day one. Checkout provides a hosted page, Elements provides embeddable form fields, and Billing handles subscriptions, invoices, and usage-based pricing.

The CLI forwards webhooks to your local machine, which removes the main pain of developing payment flows. Newer products cover tax, fraud, and payouts for marketplaces, and there is an MCP server and tooling aimed at agent-driven commerce.

It charges a percentage per transaction, and disputes and compliance still need attention. Handling webhooks idempotently and verifying signatures is essential. For most software products, it is the default way to get paid.
