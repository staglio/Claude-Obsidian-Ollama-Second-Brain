---
title: "Each step can change data shape downstream"
type: concept
sources: [archive/2026-11/github-superstore-sql-powerbi.md]
related: ["[[silent-null-on-format-mismatch]]", "[[csv-delimiter-ambiguity]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: data-cleaning
tags: [pipeline, pandas, dates]
status: new
---

## Idea
A format assumption made at step 1 does not survive automatically to step 3. Re-check formats after each transformation.

## Why it matters
Pipelines break at the joints between tools.

## Example
pandas `to_datetime` + `to_csv` wrote ISO dates (`2016-11-08`), but SQL still expected `M/D/YYYY` → Error 1411.

## Test yourself
- Why did the date format change between pandas and MySQL?
