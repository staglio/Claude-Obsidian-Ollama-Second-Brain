---
title: "Superstore Sales Analysis (SQL + Power BI)"
type: source-summary
sources: [archive/2026-11/github-superstore-sql-powerbi.md, https://github.com/staglio/superstore-sql-powerbi]
related: ["[[association-vs-causation]]", "[[case-when-bucketing]]", "[[chart-choice-and-formatting]]", "[[count-distinct-vs-count]]", "[[csv-delimiter-ambiguity]]", "[[cte-for-two-step-comparison]]", "[[dax-divide-vs-slash]]", "[[define-metrics-precisely]]", "[[silent-null-on-format-mismatch]]", "[[staging-table-as-text]]", "[[transformations-change-data-shape]]", "[[validate-before-cast]]", "[[views-as-bi-interface]]", "[[weighted-vs-unweighted-benchmark]]"]
created: 2026-11-26
last-updated: 2026-11-26
---

## What it is
My end-to-end retail analytics project: CSV → pandas → MySQL → Power BI.

## Key points
- Margin 12.47% on $2.3M sales; discounts >20% → −37.3% margin, −$135K profit (~47% of total).
- Loss-makers: Tables, Bookcases, Supplies. Central and South regions below average.
- Main lesson: diagnosis > fix (CSV column shift, date format mismatch).
- Extensions to do: time trend, discount by sub-category, shipping, customer segments.

## Notes produced
- [[association-vs-causation]]
- [[case-when-bucketing]]
- [[chart-choice-and-formatting]]
- [[count-distinct-vs-count]]
- [[csv-delimiter-ambiguity]]
- [[cte-for-two-step-comparison]]
- [[dax-divide-vs-slash]]
- [[define-metrics-precisely]]
- [[silent-null-on-format-mismatch]]
- [[staging-table-as-text]]
- [[transformations-change-data-shape]]
- [[validate-before-cast]]
- [[views-as-bi-interface]]
- [[weighted-vs-unweighted-benchmark]]
