---
name: DVC
slug: dvc
rank: 48
website: https://dvc.org
description: Version control for data and models that works alongside Git, storing large files in remote storage and tracking ML pipelines.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: treeverse/dvc
logo: https://github.com/treeverse.png?size=96
docs_url: https://dvc.org/doc
categories: [ml-frameworks, version-control]
tags: [data-versioning, mlops, pipelines, git, reproducibility]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Tracks large datasets and models with small pointer files in Git
  - Remote storage on S3, GCS, Azure, SSH, and more
  - Reproducible pipelines defined in dvc.yaml
  - Experiment tracking and comparison
install: |
  pip install dvc
---

Git was not built for multi-gigabyte datasets. DVC keeps small metadata files in your repository and puts the large data in cloud storage, so a checkout can recreate the exact data a model was trained on. Pipelines describe how data flows through preprocessing and training, and DVC reruns only the stages that changed.

It fits teams that want reproducibility without a heavy platform. The learning curve includes remotes, caches, and pipeline files, and some teams now prefer lakeFS or a plain object store with good conventions.
