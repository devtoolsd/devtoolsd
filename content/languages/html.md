---
name: HTML
slug: html
rank: 96
description: The standard markup language of the web, describing the structure and meaning of pages through elements and attributes.
website: https://html.spec.whatwg.org
github: whatwg/html
year: 1993
paradigm: [declarative, markup]
featured: false
tags: [web, markup, frontend, accessibility, semantics]
---

HTML is the skeleton of every web page. Tim Berners-Lee created it at CERN in the early 1990s, and today it is a living standard maintained by the WHATWG, which browser vendors collaborate on. Elements such as headings, links, forms, and images tell the browser what each part of a document is, and CSS and JavaScript then style and animate them.

Writing good HTML is more than closing tags. Semantic elements like `nav`, `main`, `button`, and `label` give screen readers, search engines, and browsers built-in behavior you would otherwise have to rebuild with scripts. Many accessibility problems come from using generic `div` elements where a proper element exists.

It is forgiving, so errors rarely stop a page from rendering, which makes mistakes easy to miss. Validate your markup, learn the platform features such as `dialog`, `details`, and the Popover API, and you will reach for JavaScript less often. Every framework in this directory ultimately produces HTML.
