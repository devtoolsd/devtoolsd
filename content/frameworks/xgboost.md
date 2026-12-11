---
name: XGBoost
slug: xgboost
rank: 76
language: python
description: Optimized gradient boosting library that wins many tabular-data competitions, with APIs for Python, R, Java, and more.
logo: https://github.com/dmlc.png?size=96
website: https://xgboost.ai
github: dmlc/xgboost
year: 2014
pricing: free
open_source: true
license: Apache-2.0
tool_type: data
tags: [ml, gradient-boosting, tabular, python, classification]
related_frameworks: [scikit-learn, pandas]
features:
  - "Gradient-boosted decision trees with regularization"
  - "CPU, multi-core, and GPU training"
  - "Distributed training on Spark, Dask, and others"
  - "scikit-learn compatible interface"
install:
  pip: "pip install xgboost"
---

For tabular data, a well-tuned gradient boosted tree model often beats a neural network, and XGBoost made that practical. It dominated Kaggle competitions for years and remains a default baseline for classification, regression, and ranking problems on spreadsheets and database tables.

It trains quickly, handles missing values, and offers regularization and early stopping that help avoid overfitting. A scikit-learn style interface makes it easy to drop into pipelines, and GPU and distributed training are supported.

LightGBM and CatBoost are close competitors, and the best choice depends on your data. Try all three on the same split before you commit. XGBoost's documentation and community are the most extensive of the group.
