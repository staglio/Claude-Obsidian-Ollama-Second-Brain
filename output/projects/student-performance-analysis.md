---
title: "Student Performance Analysis"
type: project
sources: [archive/2026-11/github-student-performance-analysis.md, archive/2026-11/github-student-performance-report.md]
related: ["[[github-student-performance-analysis]]", "[[github-student-performance-report]]", "[[simple-vs-multiple-regression]]", "[[r-squared]]", "[[p-value-significance]]", "[[categorical-predictor-dummies]]", "[[association-vs-causation]]"]
created: 2026-11-26
last-updated: 2026-11-26
status: done
tools: [R, tidyverse, ggplot2, R Markdown, GitHub Pages]
repo: https://github.com/staglio/Student-Performance-Analysis
---

## In one line
Does studying more give better grades? I tested it with regression in R.

## Question
What explains a student's final grade (G3, scale 0–20): study time, or lifestyle?

## Data
UCI dataset: 395 Portuguese high-school students (maths), 33 variables (family, habits, grades).

## How I did it
1. **Explore:** study time has 4 groups (<2h, 2–5h, 5–10h, >10h) → treated as categories, not numbers. Boxplot.
2. **Simple model:** grade ~ study time.
3. **Multiple model:** grade ~ study time + internet at home + absences + going out with friends.
4. **Read the output:** effect size, p-value, R².
5. Published as an R Markdown report on GitHub Pages.

## Results
- **Study time alone explains almost nothing:** 1.3% of grade differences.
- 5–10h of study: +1.35 points vs <2h, but only borderline (p = 0.06). No extra gain above 10h.
- Multiple model explains a bit more: **4%**.
- **Going out with friends** is the only clear effect: −0.55 points per level (p = 0.008).
- Internet at home: +1.18 points, borderline (p = 0.06). Absences: no effect.
- Grades of 0 probably mean "missed the exam", not a real score.

## What I learned
- [[r-squared]] — a model can have a significant variable and still explain very little.
- [[p-value-significance]] — "significant" ≠ "big", and 0.06 is "maybe".
- [[simple-vs-multiple-regression]] — adding variables changes each effect.
- [[categorical-predictor-dummies]] — each group is compared to a baseline group.
- [[association-vs-causation]] — going out goes with lower grades; it may not cause them.

## Limits & next steps
- Low R² → most of what drives grades is missing (e.g. past grades G1/G2, family, school).
- Zero grades kept in; they distort the results.
- Next (suggestion): remove the zeros, test more variables, check model assumptions (residual plots).

## How I explain it (30 sec)
> I asked whether studying more leads to better grades, using data on 395 students and linear regression in R. Surprisingly, study time explained only 1% of the differences in grades. Adding lifestyle variables helped a bit: going out with friends was the only clear effect, about half a point lower per level. The lesson: a variable can be significant while the model still explains very little, so always read R² next to the p-values.
