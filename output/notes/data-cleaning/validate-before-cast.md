---
title: "A cast error is a symptom, not a diagnosis"
type: concept
sources: [archive/2026-11/github-superstore-sql-powerbi.md]
related: ["[[staging-table-as-text]]", "[[csv-delimiter-ambiguity]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: data-cleaning
tags: [sql, debugging, regex]
status: new
---

## Idea
Before casting, check staging columns against the expected pattern (e.g. REGEXP for numbers). The bad rows show the real cause.

## Why it matters
Generic errors ("row -1") hide the problem. Pattern checks find it fast.

## Example
`WHERE sales NOT REGEXP '^-?[0-9]*\\.?[0-9]+$'` returned "Executive Red", "Black" → columns had shifted, values were not dirty.

## Test yourself
- What did the REGEXP check reveal in the Superstore project?
- Why is a pattern check faster than re-running the cast?
