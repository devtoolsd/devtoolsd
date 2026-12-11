---
name: Apache Spark
slug: apache-spark
rank: 86
language: scala
description: Unified engine for large-scale data processing, with SQL, streaming, machine learning, and graph APIs in Scala, Python, Java, and R.
logo: https://github.com/apache.png?size=96
website: https://spark.apache.org
github: apache/spark
year: 2014
pricing: free
open_source: true
license: Apache-2.0
tool_type: data
tags: [big-data, distributed, sql, streaming, scala, python]
related_frameworks: [polars, airflow, dbt]
features:
  - "In-memory distributed DataFrames and SQL"
  - "Structured Streaming for continuous data"
  - "MLlib for machine learning at scale"
  - "PySpark, Scala, Java, and R APIs"
  - "Runs on Kubernetes, YARN, and managed platforms like Databricks"
install:
  pip: "pip install pyspark"
---

Spark replaced MapReduce as the standard engine for big data processing. You describe a transformation on a DataFrame, and Spark plans it, splits it across a cluster, and runs it in memory with spill to disk when needed. The SQL interface means analysts can use it as easily as engineers.

It handles batch jobs, streaming, and machine learning in one system, and managed versions on Databricks, EMR, and Google Cloud make it easy to rent. PySpark is how most people use it today.

For data that fits on one machine, Polars or DuckDB are faster and far simpler. Spark earns its overhead once datasets reach hundreds of gigabytes or terabytes and need to run on a shared cluster.
