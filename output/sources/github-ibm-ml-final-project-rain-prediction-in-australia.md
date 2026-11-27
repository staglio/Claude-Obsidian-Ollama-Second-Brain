---
title: "Rain Prediction — IBM ML Final Project"
type: source-summary
sources: [archive/2026-11/github-ibm-ml-final-project-rain-prediction-in-australia.md, https://github.com/staglio/ibm-ml-final-project-rain-prediction-in-australia]
related: ["[[class-imbalance]]", "[[gridsearchcv-tuning]]", "[[realistic-target-framing]]", "[[sklearn-pipeline-columntransformer]]", "[[stratified-k-fold]]"]
created: 2026-11-26
last-updated: 2026-11-26
---

## What it is
Random Forest classifier predicting daily rain near Melbourne (weatherAUS).

## Key points
- ~7,500 rows from 3 stations after filtering.
- Target reframed to RainToday.
- Pipeline: ColumnTransformer + Random Forest (balanced), GridSearchCV, 5-fold stratified CV.
- 85% accuracy vs 76% baseline (from CV — to verify).

## Notes produced
- [[class-imbalance]]
- [[gridsearchcv-tuning]]
- [[realistic-target-framing]]
- [[sklearn-pipeline-columntransformer]]
- [[stratified-k-fold]]
