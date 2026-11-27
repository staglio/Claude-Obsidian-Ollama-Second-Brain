---
title: "Precision vs recall"
type: comparison
sources: [archive/2026-11/github-rain-prediction-notebook.md]
related: ["[[class-imbalance]]", "[[stratified-k-fold]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: machine-learning
tags: [classification, metrics]
status: new
---

## Idea
Precision: when the model says "yes", how often is it right? Recall: of all real "yes" cases, how many did it catch?

## Why it matters
Choose by cost of errors. Missing a real case (false negative) → push recall. False alarms costly → push precision.

## Example
Rain model, "Yes" class: precision 0.73, recall 0.58 → misses 42% of rainy days. For a rain warning, raise recall (e.g. lower the decision threshold).

## Test yourself
- Define precision and recall in one sentence each.
- Which matters more for a rain warning, and why?
