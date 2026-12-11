---
name: Polars
slug: polars
rank: 82
language: rust
description: Fast DataFrame library written in Rust, with a lazy query engine, multi-threaded execution, and Python bindings.
logo: https://github.com/pola-rs.png?size=96
website: https://pola.rs
github: pola-rs/polars
year: 2020
pricing: free
open_source: true
license: MIT
tool_type: data
tags: [dataframes, rust, python, analytics, arrow, performance]
related_frameworks: [pandas, numpy]
features:
  - "Lazy evaluation with a query optimizer"
  - "Multi-threaded execution by default"
  - "Apache Arrow memory format"
  - "Streaming engine for data larger than memory"
  - "Python, Rust, Node.js, and R bindings"
install:
  pip: "pip install polars"
  cargo: "cargo add polars"
---

Polars is what many people wish pandas had been. It is written in Rust, uses Apache Arrow for memory, runs on all your cores, and offers a lazy API that builds a query plan and optimizes it before touching data. On large files the speed difference can be dramatic.

The expression syntax takes some getting used to if you come from pandas, but it is consistent and composable, and there is no confusing index. A streaming engine lets you process datasets bigger than memory on a single machine.

Pandas still has the larger ecosystem, so some libraries expect pandas objects, though conversion is cheap. For new analytics code, especially with medium to large data, Polars has become a strong first choice.

## Quick start

```python
import polars as pl

df = pl.read_csv("sales.csv")
out = (
    df.filter(pl.col("amount") > 100)
      .group_by("region")
      .agg(pl.col("amount").sum().alias("total"))
)
print(out)
```
