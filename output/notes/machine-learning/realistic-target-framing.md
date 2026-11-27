---
title: "Frame the target with data available at prediction time"
type: concept
sources: [archive/2026-11/github-ibm-ml-final-project-rain-prediction-in-australia.md]
related: ["[[sklearn-pipeline-columntransformer]]", "[[class-imbalance]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: machine-learning
tags: [leakage, problem-framing]
status: new
---

## Idea
Choose a target so that all features exist when the prediction is made.

## Why it matters
Otherwise the model looks good in tests and fails in reality.

## Example
Target reframed from `RainTomorrow` to `RainToday`, using measurements up to the previous evening.

## Test yourself
- Why was the target changed to RainToday?
