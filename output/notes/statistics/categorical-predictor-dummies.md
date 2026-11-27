---
title: "Categories in regression: dummy variables"
type: concept
sources: [archive/2026-11/github-student-performance-report.md]
related: ["[[simple-vs-multiple-regression]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: statistics
tags: [regression, r]
status: new
---

## Idea
A category becomes 0/1 "dummy" columns. One group is the baseline; each coefficient = difference from the baseline. In R: `factor()`.

## Why it matters
Ordered groups (like hour ranges) are not real numbers; treating them as numbers forces a straight-line effect.

## Example
Study time: baseline "<2 hours" → intercept 10.05 = its average grade. "5–10 hours" coefficient +1.35 = difference from baseline.

## Test yourself
- What does the intercept mean with a categorical predictor?
- Why convert study time to a factor?
