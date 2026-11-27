---
title: "Superstore Sales Analysis"
type: project
sources: [archive/2026-11/github-superstore-sql-powerbi.md]
related: ["[[github-superstore-sql-powerbi]]", "[[staging-table-as-text]]", "[[validate-before-cast]]", "[[csv-delimiter-ambiguity]]", "[[case-when-bucketing]]", "[[cte-for-two-step-comparison]]", "[[views-as-bi-interface]]", "[[dax-divide-vs-slash]]", "[[association-vs-causation]]", "[[count-distinct-vs-count]]"]
created: 2026-11-26
last-updated: 2026-11-26
status: done
tools: [Python, pandas, MySQL, Power BI, DAX]
repo: https://github.com/staglio/superstore-sql-powerbi
---

## In one line
I took a store's sales data and found where it loses money.

## Question
The store sells a lot ($2.3M) but keeps little profit (12 cents per dollar). Why?

## Data
~10,000 sales lines (5,009 orders) from a fake US store, 2014–2017. Kaggle "Sample Superstore".

## How I did it
1. **Clean** the file with Python. Product names had commas that broke the columns → saved the file with `;` instead.
2. **Load** into a MySQL database in two steps: first everything as text, then convert to numbers and dates. Count rows after each step.
3. **Ask 4 questions** with SQL: total numbers · which products lose money · how discounts affect profit · which regions are below average.
4. **Show it** in a Power BI dashboard: 3 KPI cards, loss-makers chart, discount chart, map.

## Results
- **Big discounts are the problem.** Above 20% discount the store loses 37 cents on every dollar sold.
- That band alone wiped out **$135K** of profit, about **half** of all profit.
- **Tables** lose the most money. Bookcases and Supplies also lose.
- **Central** and **South** regions earn less than the others.

## What I learned
- [[validate-before-cast]] — an error message is a clue, not the answer.
- [[staging-table-as-text]] — first check the data arrived, then check it is right.
- [[count-distinct-vs-count]] — know what one row means before counting.
- [[association-vs-causation]] — discounts go with losses, but I can't prove they cause them.

## Limits & next steps
- Fake data → shows the method, not a real business.
- Can't prove cause: discounted items may just be bad products.
- To do: monthly trend, discount per product type, shipping, customer segments.

## How I explain it (30 sec)
> A store sells a lot but keeps little profit. I cleaned the data in Python, loaded it into MySQL, analyzed it with SQL and built a Power BI dashboard. The answer: discounts above 20% turn sales into losses and wipe out about half of total profit, mostly on tables. Biggest lesson: when an import failed, checking the data pattern showed the real problem (shifted columns) much faster than reading the error.
