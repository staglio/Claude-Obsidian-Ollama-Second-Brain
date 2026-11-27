---
title: "Stratified k-fold cross-validation"
type: concept
sources: [archive/2026-11/github-ibm-ml-final-project-rain-prediction-in-australia.md]
related: ["[[class-imbalance]]", "[[gridsearchcv-tuning]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: machine-learning
tags: [validation]
status: new
---

## Idea
Split data into k folds keeping the same class proportions in each fold. Train on k−1, test on 1, repeat.

## Why it matters
With imbalanced classes, random folds can have too few minority cases.

## Example
`StratifiedKFold(5)` inside `GridSearchCV` for the rain classifier.

## Test yourself
- Why stratify the folds?
- What does k=5 mean?
