---
title: "Weighted vs unweighted average answer different questions"
type: comparison
sources: [archive/2026-11/github-superstore-sql-powerbi.md]
related: ["[[cte-for-two-step-comparison]]", "[[define-metrics-precisely]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: statistics
tags: [averages, benchmark]
status: new
---

## Idea
Unweighted mean of group values → *which groups underperform peers?* Volume-weighted total → *which groups drag down the total?*

## Why it matters
Pick the benchmark that matches your question. Check if the conclusion holds under both.

## Example
Regions: unweighted 12.07% vs company margin 12.47%. Central and South below both → robust.

## Test yourself
- Which question does each benchmark answer?
- What makes a conclusion robust to benchmark choice?
