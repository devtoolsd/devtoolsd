---
name: Heroku
slug: heroku
rank: 52
website: https://www.heroku.com
description: The original platform as a service, where you push code with Git and the platform builds and runs it.
tool_type: cloud
pricing: paid
open_source: false
github: heroku/cli
logo: https://github.com/heroku.png?size=96
docs_url: https://devcenter.heroku.com
categories: [paas-hosting]

tags: [paas, buildpacks, deployment, dynos, salesforce]
platforms: [web]
company: Salesforce
features:
  - git push heroku main deploys the app
  - Buildpacks detect and build many languages
  - Managed Postgres and Redis
  - Add-ons marketplace
  - Review apps and pipelines
install: |
  brew tap heroku/brew && brew install heroku
---

Heroku invented the push-to-deploy workflow in 2007. You write a Procfile, push your repository, and Heroku builds it with a buildpack and runs it on dynos. The Twelve-Factor App methodology came from the people who built it, and its ideas shaped how a generation designed cloud apps.

Salesforce acquired it in 2010, and over time its momentum slowed, particularly after the free plans were removed in late 2022. It remains reliable and easy to use, with a mature add-on marketplace, but pricier than newer rivals.

Many developers still know it fondly, and it is a fine choice for straightforward apps and teams who value stability. Render, Railway, and Fly.io are the usual alternatives for new projects.
