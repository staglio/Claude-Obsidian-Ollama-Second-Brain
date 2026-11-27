---
title: "DAX: use DIVIDE instead of /"
type: comparison
sources: [archive/2026-11/github-superstore-sql-powerbi.md]
related: ["[[views-as-bi-interface]]", "[[define-metrics-precisely]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: powerbi
tags: [dax, measures]
status: new
---

## Idea
`DIVIDE(a, b)` returns blank on division by zero; `/` returns an error.

## Why it matters
Ratios like Margin % stay safe when a filter leaves zero sales.

## Example
`Margin % = DIVIDE(SUM(vw_sales_summary[profit]), SUM(vw_sales_summary[sales]))`

## Test yourself
- What does DIVIDE return when the denominator is 0?
