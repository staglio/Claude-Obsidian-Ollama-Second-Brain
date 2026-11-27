---
title: "Handle class imbalance; look beyond accuracy"
type: concept
sources: [archive/2026-11/github-ibm-ml-final-project-rain-prediction-in-australia.md, archive/2026-11/github-rain-prediction-notebook.md]
related: ["[[precision-vs-recall]]", "[[stratified-k-fold]]", "[[sklearn-pipeline-columntransformer]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: machine-learning
tags: [classification, metrics]
status: new
---

## Idea
When one class dominates, accuracy is misleading. Compare to the baseline, use `class_weight='balanced'`, read recall and the confusion matrix.

## Why it matters
A model that always predicts the majority class already scores high.

## Example
Rain data: ~76% "No rain" → baseline 76%. Random Forest reached 85% (CV and test), but caught only 58% of rainy days.

## Test yourself
- What is the baseline accuracy here?
- Which metrics matter more than accuracy?
