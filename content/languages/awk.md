---
name: AWK
slug: awk
rank: 37
description: Pattern-action text processing language, a one-liner powerhouse for parsing and transforming structured text files.
website: https://gnu.org/software/gawk/
year: 1977
paradigm: [scripting, declarative, imperative]
typing: dynamic
compilation: interpreted
tags: [scripting, text-processing, unix, data, cli, devops]
---

AWK processes text files line by line, matching each line against patterns and executing corresponding actions. A one-liner can sum a column, filter rows, reformat CSV, or extract fields from log files. gawk (GNU AWK) extends the original with network I/O, arrays, and Unicode. AWK is available on every Unix-like system and remains invaluable for data wrangling in pipelines.

Awk is installed almost everywhere, which makes it handy for quick text processing on servers and in shell pipelines. It is best for column-oriented data and one-off transformations. Once a script grows beyond a page, Python or Perl will be easier to maintain, and tools like jq and Miller handle JSON and CSV more cleanly.
