---
title: "Know the grain: COUNT(DISTINCT) vs COUNT(*)"
type: comparison
sources: [archive/2026-11/github-superstore-sql-powerbi.md]
related: ["[[define-metrics-precisely]]", "[[case-when-bucketing]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: sql
tags: [sql, metrics]
status: new
---

## Idea
Check what one row means before counting. If one row = one line item, orders = `COUNT(DISTINCT order_id)`.

## Why it matters
Wrong grain = wrong KPI, often by a large factor.

## Example
Superstore: 9,994 rows but 5,009 orders. `COUNT(*)` would almost double the order count.

## Test yourself
- What is the grain of the Superstore dataset?
- How many orders vs rows?
