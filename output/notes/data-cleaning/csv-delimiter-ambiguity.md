---
title: "Commas inside fields shift CSV columns"
type: concept
sources: [archive/2026-11/github-superstore-sql-powerbi.md]
related: ["[[validate-before-cast]]", "[[transformations-change-data-shape]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: data-cleaning
tags: [csv, pandas]
status: new
---

## Idea
If text fields contain commas or quotes, a weak importer splits them and shifts every next column. Fix at source: parse with a proper CSV parser, export with a delimiter that never appears in the data.

## Why it matters
Column shifts break types silently and look like dirty data.

## Example
pandas (RFC-compliant quoting) → export with `;` because no field contains a semicolon.

## Test yourself
- Why was `;` a safe delimiter here?
- What symptom did the column shift produce?
