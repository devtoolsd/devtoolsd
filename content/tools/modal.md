---
name: Modal
slug: modal
rank: 66
website: https://modal.com
description: Serverless cloud for running Python code and GPU workloads, defined with decorators and no infrastructure files.
tool_type: cloud
pricing: freemium
open_source: false
github: modal-labs/modal-client
logo: https://github.com/modal-labs.png?size=96
docs_url: https://modal.com/docs
categories: [cloud-platforms]

tags: [gpu, serverless, python, ml, inference, batch]
platforms: [web]
languages: [python]
language: python
company: Modal Labs
features:
  - Define container images and functions in Python
  - On-demand GPUs billed by the second
  - Web endpoints, cron jobs, and batch jobs
  - Fast cold starts and large volume storage
  - Sandboxes for running untrusted code
install: |
  pip install modal
---

Modal lets you run Python on cloud machines by adding a decorator to a function. You describe the container image in code, ask for a GPU if you need one, and Modal handles scheduling, scaling, and billing by the second. For machine learning work, where getting a GPU at the right moment is half the battle, that is a relief.

People use it for model inference endpoints, batch processing, fine-tuning jobs, and sandboxed code execution for agents. The development loop is quick because you can run the same file locally or in the cloud with one command.

It is a closed, managed service, so you are tied to its platform and pricing. The free monthly credits make experimenting easy. For steady, predictable load, renting dedicated GPUs elsewhere can be cheaper, but for bursty work Modal is hard to beat.
