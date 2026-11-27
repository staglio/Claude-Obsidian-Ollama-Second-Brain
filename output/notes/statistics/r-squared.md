---
title: "R²: how much the model explains"
type: concept
sources: [archive/2026-11/github-student-performance-report.md]
related: ["[[simple-vs-multiple-regression]]", "[[p-value-significance]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: statistics
tags: [regression, metrics]
status: new
---

## Idea
R² = share of the differences in the outcome that the model explains (0–100%). Adjusted R² adds a penalty for extra variables.

## Why it matters
A model can have significant variables and still explain almost nothing. Always read R² next to p-values.

## Example
Grades ~ study time: R² = 1.3%. Adding 3 lifestyle variables: 4%. → 96% of grade differences unexplained.

## Test yourself
- What does R² = 4% mean in plain words?
- Why use adjusted R² when adding variables?
