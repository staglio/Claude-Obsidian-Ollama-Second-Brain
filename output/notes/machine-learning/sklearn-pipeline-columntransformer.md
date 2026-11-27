---
title: "Preprocess with Pipeline + ColumnTransformer"
type: concept
sources: [archive/2026-11/github-ibm-ml-final-project-rain-prediction-in-australia.md]
related: ["[[gridsearchcv-tuning]]", "[[realistic-target-framing]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: machine-learning
tags: [scikit-learn, preprocessing]
status: new
---

## Idea
`ColumnTransformer` applies different steps to different columns (scale numbers, one-hot encode categories). Wrap it with the model in a `Pipeline`.

## Why it matters
Preprocessing is fit only on training folds → no leakage during cross-validation.

## Example
Numeric → `StandardScaler`; categorical → `OneHotEncoder`; then `RandomForestClassifier`.

## Test yourself
- Why put preprocessing inside the pipeline?
