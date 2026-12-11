---
name: The Twelve-Factor App
slug: twelve-factor-app
rank: 80
website: https://12factor.net
tool_type: guide
description: A methodology for building software-as-a-service apps that are maintainable, scalable, and portable.
free: true
tags:
  - architecture
  - best-practices
  - devops
  - saas
---

The Twelve-Factor App is a methodology for building software-as-a-service applications, written by developers at Heroku based on their experience running thousands of apps. It lists twelve principles for making applications portable, easy to deploy, and able to scale without major changes.

The twelve factors cover areas like configuration in environment variables, treating logs as streams, and keeping processes stateless. They map well onto containers, Kubernetes, and platforms like Heroku and Fly.io. Some points feel dated, such as the lack of discussion on secrets management or observability, but the core ideas are still useful for designing deployable services.
