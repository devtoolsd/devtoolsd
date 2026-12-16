---
name: NeoMundi Evidence Verify
slug: neomundi-evidence-verify
rank: 35
website: https://github.com/neomundi-io/neomundi-evidence-gateway
description: Checks AI execution evidence archives, detached attestations, and OpenTimestamps proof bindings offline.
tool_type: cli
pricing: free
open_source: true
license: Apache-2.0
github: neomundi-io/neomundi-evidence-gateway
docs_url: https://pypi.org/project/neomundi-evidence-verify/
categories: [security]
tags: [verification, attestation, audit]
languages: [python]
language: python
install: |
  pip install neomundi-evidence-verify
---

NeoMundi Evidence Verify is a Python command-line tool for reviewing exported evidence from AI executions. Run it locally on an archive to check its structure and digests, or use the attestation command with a trust store to examine a detached signature.

Use it when a reviewer needs to check an artifact without access to the service that produced it. The verification report describes checks performed and missing prerequisites. A valid archive or signature establishes properties of the record, while assessing the answer itself requires the source material and evaluation criteria.
