---
name: ROZO Checkout
slug: rozo-checkout
rank: 32
website: https://rozo.ai
description: A CLI and agent skill for paying OpenRouter invoices with crypto from a wallet or exchange.
tool_type: cli
pricing: paid
open_source: true
license: MIT
github: RozoAI/rozo-checkout-skill
logo: https://avatars.githubusercontent.com/u/202579225?v=4
docs_url: https://docs.rozo.ai/products/checkout
categories: [cli-utilities, agent-tools]
tags: [payments, stablecoins, openrouter, cli]
language: javascript
company: ROZO
features:
  - Preview the quote for a Coinbase payment link
  - Select a token and network for the deposit
  - Check payment status by order ID or payment link
install: |
  npx @rozoai/checkout --help
---

Suppose you want to buy OpenRouter credits and have USDT on Solana. Pass the Coinbase payment link from OpenRouter to `rozo-checkout quote` to see which assets and networks the invoice supports. If Solana USDT is available, you can select it with `--with usdt-solana` when you run `pay`. Review the amount and fees before confirming the order and sending funds from your wallet.

The separate quote and payment steps are useful when a coding assistant prepares a top-up and you want to approve the cost yourself. The CLI is open source, but payments carry fees and the deposit instructions expire. If you can already pay the invoice directly from your wallet, that route saves a step.
