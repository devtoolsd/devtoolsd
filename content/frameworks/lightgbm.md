---
name: LightGBM
slug: lightgbm
rank: 66
language: python
description: Gradient boosting framework from Microsoft that trains fast on large tabular datasets using histogram-based and leaf-wise tree growth.
logo: https://github.com/lightgbm-org.png?size=96
website: https://lightgbm.readthedocs.io
github: lightgbm-org/LightGBM
year: 2016
pricing: free
open_source: true
license: MIT
tool_type: data
tags: [machine-learning, gradient-boosting, tabular, python, performance]
related_frameworks: [xgboost, scikit-learn, catboost]
features:
  - "Fast training with low memory use"
  - "Native handling of categorical features"
  - "GPU and distributed training"
  - "scikit-learn compatible API"
install:
  pip: "pip install lightgbm"
---

LightGBM is one of the top three gradient boosting libraries, and many Kaggle winners use it. Its leaf-wise growth and histogram binning make training quick on datasets with millions of rows.

It tends to need more care against overfitting on small data. Try it alongside XGBoost and CatBoost, since the best performer varies by dataset.
