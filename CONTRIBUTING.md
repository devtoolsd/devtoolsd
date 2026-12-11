# Contributing to DevTools Directory

All data lives as Markdown files with YAML frontmatter. No database, no login, no backend — just a PR.

## Quick start

1. Fork the repository
2. Create a file in the appropriate `content/` directory
3. Fill in the YAML frontmatter (see schemas below)
4. Open a Pull Request — title it `add: Name` or `fix: Name`

---

## Content directories

| Content type | Directory             | URL pattern               |
|--------------|-----------------------|---------------------------|
| Tools        | `content/tools/`      | `/tools/{slug}/`          |
| Languages    | `content/languages/`  | `/languages/{slug}/`      |
| Frameworks   | `content/frameworks/` | `/frameworks/{slug}/`     |
| Stacks       | `data/stacks/`        | `/stacks/{slug}/`         |
| Learning Paths | `content/paths/`    | `/paths/{slug}/`          |
| Books        | `content/books/`      | `/books/{slug}/`          |
| Courses      | `content/courses/`    | `/courses/{slug}/`        |
| Resources    | `content/resources/`  | `/resources/{slug}/`      |
| Blog posts   | `content/blog/`       | `/blog/{slug}/`           |

---

## Tool schema

File: `content/tools/your-tool-slug.md`

```markdown
---
name: Tool Name
slug: your-tool-slug
rank: 50          # 1-100, higher = more important (see "Ranking")
website: https://example.com
description: One sentence describing what this tool does.
long_description: |
  Optional extended description. Markdown supported.

tool_type: editor        # editor | ai | cli | devops | cloud | database | testing | api |
                    # monitoring | security | build | runtime | messaging | platform |
                    # design | productivity | framework | library | other
pricing: free       # free | freemium | paid
open_source: true
license: MIT

github: owner/repo  # e.g. microsoft/vscode
logo: /img/logos/tools/my-tool.svg       # local preferred; https:// URL also accepted
docs_url: https://docs.example.com

categories:
  - ides-editors    # use slugs from data/categories.yaml
  - extensions

tags:
  - productivity
  - autocomplete

platforms:
  - windows
  - macos
  - linux

languages:
  - typescript

features:
  - Intelligent code completion
  - Built-in Git integration

install: |
  # e.g.
  brew install --cask visual-studio-code

language: typescript   # primary language slug → links to /languages/typescript/
frameworks:            # frameworks this tool works with (slugs)
  - react
  - nextjs

company: Microsoft
featured: false
---
```

---

## Book schema

File: `content/books/your-book-slug.md`

```markdown
---
name: Book Title
slug: your-book-slug
rank: 50          # 1-100, higher = more important (see "Ranking")
website: https://example.com/buy
author: Author Name
year: 2023
description: One sentence description.
free: false
tags:
  - software-engineering
  - best-practices
categories:
  - software-engineering
---

Optional extended Markdown description below the frontmatter.
```

---

## Course schema

File: `content/courses/your-course-slug.md`

```markdown
---
name: Course Title
slug: your-course-slug
rank: 50          # 1-100, higher = more important (see "Ranking")
website: https://example.com/course
provider: Coursera
author: Instructor Name
free: true
description: What this course teaches.
tags:
  - python
  - beginner
---
```

---

## Resource schema

File: `content/resources/your-resource-slug.md`

```markdown
---
name: Resource Name
slug: your-resource-slug
rank: 50          # 1-100, higher = more important (see "Ranking")
website: https://example.com
tool_type: guide       # guide | website | cheatsheet | newsletter | podcast | video | repo
description: What this resource is about.
free: true
tags:
  - architecture
  - devops
---
```

---

## Stack schema

Stacks live in `data/stacks/` as plain YAML (no frontmatter needed).

File: `data/stacks/your-stack-slug.yaml`

```yaml
name: Stack Name
slug: your-stack-slug
rank: 50          # 1-100, higher = more important (see "Ranking")
description: One sentence overview.
long_description: |
  Extended Markdown description.
color: "#c678dd"    # accent color for this stack (One Dark Pro hex)
language: javascript  # dominant language slug
frameworks:           # framework slugs used in this stack (shown on framework pages)
  - react
  - express
tools:
  - visual-studio-code   # slugs matching content/tools/*.md filenames
  - nodejs
  - postgresql
related_stacks:
  - mern             # slugs matching other data/stacks/*.yaml filenames
tags:
  - javascript
  - full-stack
```

---

## Language schema

File: `content/languages/your-language-slug.md`

```markdown
---
name: Python
slug: python
rank: 50          # 1-100, higher = more important (see "Ranking")
description: One sentence pitch.
logo: /img/logos/languages/python.svg    # or https:// URL
website: https://python.org
github: python/cpython
year: 1991
paradigm: [oop, functional, scripting]
typing: dynamic        # static | dynamic | gradual
compilation: interpreted  # compiled | interpreted | transpiled | jit
featured: false
tags: [web, data-science, scripting]
---

Optional extended Markdown body describing the language ecosystem.
```

---

## Framework schema

File: `content/frameworks/your-framework-slug.md`

```markdown
---
name: Django
slug: django
rank: 50          # 1-100, higher = more important (see "Ranking")
language: python       # parent language slug → links to /languages/python/
description: One sentence pitch.
logo: /img/logos/frameworks/django.svg   # or https:// URL
website: https://djangoproject.com
github: django/django
year: 2005
pricing: free          # free | freemium | paid
open_source: true
license: BSD-3-Clause
tool_type: web         # web | mobile | desktop | data | testing | ai | game | other
tags: [web, orm, mvc, python]
related_frameworks: [flask, fastapi]   # sibling framework slugs
---

Optional extended Markdown body.
```

---

## Learning Path schema

File: `content/paths/your-path-slug.md`

```markdown
---
name: Learn Python Web Dev
slug: learn-python-web
rank: 50          # 1-100, higher = more important (see "Ranking")
description: One sentence summary.
language: python       # language slug
level: beginner        # beginner | intermediate | advanced
duration: "~3 months"
tags: [python, django, web]
steps:
  - type: course       # course | book | tool | framework | resource
    slug: cs50
    note: Why this step matters.
  - type: framework
    slug: django
    note: The framework you'll build with.
  - type: tool
    slug: postgresql
    note: Your production database.
---

Optional Markdown body with context, prerequisites, and tips.
```

---

## Blog post schema

File: `content/blog/your-post-slug.md`

```markdown
---
title: Post Title
date: 2025-01-15
author: Your Name
tags:
  - devops
  - tutorial
---

Your Markdown content here.
```

---

## Categories

Tools use a controlled set of `categories` so the filter sidebar stays useful. Pick one to three from this list. If nothing fits, open an issue before inventing a new one.

```
agent-tools, ai-app-builders, ai-code-review, ai-coding-agents, ai-ides, ai-models, ai-standards, analytics, api-tools, backend-as-a-service, build-tools, ci-cd, cli-utilities, cloud-platforms, cms, code-quality, containers, data-engineering, data-science, database-tools, databases, debugging, design, dev-environments, diagramming, documentation, editors-ides, feature-flags, infrastructure-as-code, kubernetes, llm-observability, llm-platforms, llm-runtimes, mcp, message-queues, ml-frameworks, mobile, monitoring, networking, notebooks, paas-hosting, package-managers, productivity, project-management, search-engines, security, shells, terminals, testing, vector-databases, version-control, web-frameworks, workflow-automation
```

---

## Validating your change

Run the validator before opening a PR. It needs PyYAML (`pip install pyyaml`).

```bash
python3 scripts/validate-content.py
```

It checks that `slug` matches the filename, `rank` is 1-100, required fields exist, cross references resolve, and bodies have at least two paragraphs of prose with no em dashes.

---

## Ranking

Every item has a `rank` from 1 to 100. Lists and detail pages sort by rank, highest first, and fall back to A-Z when two items share a rank.

| Rank   | Meaning                                                               | Examples                          |
|--------|-----------------------------------------------------------------------|-----------------------------------|
| 90-100 | Industry default. Most working developers have used or will use it.   | Git, VS Code, Python, PostgreSQL  |
| 75-89  | Widely adopted, a safe first choice in its category.                  | Terraform, Vitest, Gin            |
| 55-74  | Solid and well known, but a narrower audience or one of several peers.| Zellij, Meilisearch               |
| 35-54  | Niche but healthy, or a strong newcomer still earning its place.      | Odin, Nushell                     |
| 15-34  | Specialist, legacy, or experimental.                                  | Smalltalk, Forth                  |
| 1-14   | Historical curiosity, abandoned, or barely used.                      | Simula                            |

How to pick a number: look at adoption (surveys, GitHub stars, package downloads), how active the project is, and how much a typical developer would miss it. Do not rank by how much you personally like it. A maintainer can adjust ranks in a PR, and a short reason in the PR description helps.

---

## Guidelines

- **One item per PR** — easier to review (batches of related items are fine for maintainers)
- **Write the body in your own words.** At least two short paragraphs: what it is and what it is like to use, then when to pick it and when not to. Skip marketing language
- **Accurate descriptions** — copy from official site if unsure
- **Logos**: upload SVG/PNG to `static/img/logos/{section}/{slug}.svg` and set `logo: /img/logos/tools/slug.svg`; an external `https://` URL is accepted as fallback
- **Slugs** must be lowercase, hyphenated, URL-safe, and match the filename
- **No spam** — personal projects welcome if genuinely useful
- **Open source** flag must be accurate

## Editing existing entries

Use the ✏ "Edit on GitHub" button on any page, or navigate to the file directly and edit it. Open a PR with title `fix: Tool Name`.

---

Questions? Open an [issue](https://github.com/dariubs/devtools.directory/issues).
