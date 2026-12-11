---
name: Beautiful Soup
slug: beautifulsoup4
rank: 66
language: python
description: Python library for pulling data out of HTML and XML documents, with forgiving parsing and a simple API for navigating and searching the tree.
website: https://www.crummy.com/software/BeautifulSoup/bs4/doc
year: 2004
pricing: free
open_source: true
license: MIT
library_type: serialization
tags: [html, parsing, scraping, xml, python]
frameworks: []
related_libraries: [requests, httpx]
---

Beautiful Soup handles messy real-world HTML and lets you find elements with `soup.find_all("a")` or CSS selectors. It sits on top of parsers such as lxml and html5lib.

It is the usual partner of requests for small scraping scripts. It does not run JavaScript, so dynamic pages require a browser tool, and large crawls are better handled by Scrapy.
