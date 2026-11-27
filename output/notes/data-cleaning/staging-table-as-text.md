---
title: "Stage raw data as text first"
type: concept
sources: [archive/2026-11/github-superstore-sql-powerbi.md]
related: ["[[validate-before-cast]]", "[[silent-null-on-format-mismatch]]", "[[views-as-bi-interface]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: data-cleaning
tags: [sql, import]
status: new
---

## Idea
Load raw files into a staging table where every column is VARCHAR. Cast to real types in a second step.

## Why it matters
Separates two questions: *did the data arrive?* and *is the data valid?*. A failed cast no longer blocks the load.

## Example
`orders_raw` (all VARCHAR) → `INSERT ... SELECT CAST(...)` into typed `orders`. Check `COUNT(*)` = 9,994 after each step.

## Test yourself
- Why not cast directly at import time?
- What two checks confirm the typed table is correct?
