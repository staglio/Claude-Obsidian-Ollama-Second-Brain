---
title: "Bucket values with CASE WHEN"
type: concept
sources: [archive/2026-11/github-superstore-sql-powerbi.md]
related: ["[[association-vs-causation]]", "[[dax-divide-vs-slash]]", "[[cte-for-two-step-comparison]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: sql
tags: [sql, segmentation]
status: new
---

## Idea
`CASE WHEN` turns a continuous value into bands, then `GROUP BY` the band.

## Why it matters
Bands make patterns visible (e.g. a margin cliff).

## Example
Discount bands 0% / 1–20% / >20% → margin +29.5% / +11.9% / −37.3%. Same logic replicated in DAX with `SWITCH(TRUE(), ...)`.

## Test yourself
- Write a CASE WHEN for three discount bands.
- How was the same banding done in Power BI?
