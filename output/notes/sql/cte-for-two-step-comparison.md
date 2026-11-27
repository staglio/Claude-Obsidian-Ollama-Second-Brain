---
title: "Use a CTE when you must compute, then compare"
type: concept
sources: [archive/2026-11/github-superstore-sql-powerbi.md]
related: ["[[weighted-vs-unweighted-benchmark]]", "[[case-when-bucketing]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: sql
tags: [sql, cte]
status: new
---

## Idea
A CTE (`WITH ...`) computes an intermediate result you can reuse, e.g. compare each group to the average of the groups.

## Why it matters
Clearer than nested subqueries; the logic reads top-down.

## Example
`margin_by_region` CTE → keep regions where `margin_pct < AVG(margin_pct)` → Central 7.92%, South 11.93%.

## Test yourself
- Why can't this be done in a single GROUP BY?
- What benchmark does the query use?
