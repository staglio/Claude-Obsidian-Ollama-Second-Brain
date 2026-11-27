---
title: "Use a view as the interface to the BI tool"
type: concept
sources: [archive/2026-11/github-superstore-sql-powerbi.md]
related: ["[[staging-table-as-text]]", "[[dax-divide-vs-slash]]"]
created: 2026-11-26
last-updated: 2026-11-26
topic: sql
tags: [sql, powerbi, modeling]
status: new
---

## Idea
Connect the BI tool to a view, not the base table. Expose only the columns the report needs.

## Why it matters
Decouples report from table structure; smaller model; hides sensitive columns (names, IDs).

## Example
`vw_sales_summary`: 10 columns for Power BI; customer names and postal codes dropped.

## Test yourself
- Give three reasons to use a view for BI.
- Which columns were left out and why?
