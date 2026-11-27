---
title: "Some functions fail silently with NULL"
type: concept
sources: [archive/2026-11/github-superstore-sql-powerbi.md]
related: ["[[staging-table-as-text]]", "[[transformations-change-data-shape]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: data-cleaning
tags: [sql, dates, validation]
status: new
---

## Idea
`STR_TO_DATE` returns NULL on a format mismatch instead of raising an error. Always count NULLs after conversion.

## Why it matters
A wrong format string can null a whole column while the insert "succeeds".

## Example
`SELECT COUNT(*) FROM orders WHERE order_date IS NULL; -- expect 0`

## Test yourself
- Which post-load check catches a wrong date format?
- Name a function that fails silently.
