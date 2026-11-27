---
title: "Tune hyperparameters with GridSearchCV"
type: concept
sources: [archive/2026-11/github-ibm-ml-final-project-rain-prediction-in-australia.md]
related: ["[[stratified-k-fold]]", "[[sklearn-pipeline-columntransformer]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: machine-learning
tags: [tuning, scikit-learn]
status: new
---

## Idea
GridSearchCV tries every combination of chosen hyperparameters and keeps the best cross-validated one.

## Why it matters
Systematic tuning instead of guessing.

## Example
Grid over `n_estimators`, `max_depth`, `min_samples_split` for a Random Forest.

## Test yourself
- What is the cost of a large grid?
- Which three parameters were tuned?
