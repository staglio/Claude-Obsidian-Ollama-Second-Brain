---
title: "Rain Prediction — IBM ML Final Project"
type: project
sources: [archive/2026-11/github-ibm-ml-final-project-rain-prediction-in-australia.md, archive/2026-11/github-rain-prediction-notebook.md]
related: ["[[github-ibm-ml-final-project-rain-prediction-in-australia]]", "[[github-rain-prediction-notebook]]", "[[class-imbalance]]", "[[precision-vs-recall]]", "[[stratified-k-fold]]", "[[gridsearchcv-tuning]]", "[[sklearn-pipeline-columntransformer]]", "[[realistic-target-framing]]"]
created: 2026-11-26
last-updated: 2026-11-26
status: done
tools: [Python, pandas, scikit-learn, matplotlib]
repo: https://github.com/staglio/IBM-ML-Final-Project-Rain-Prediction-in-Australia
---

## In one line
A model that guesses if it will rain today, using yesterday's weather.

## Question
Can yesterday's weather (temperature, wind, humidity, pressure, clouds…) predict rain today near Melbourne?

## Data
- 145K days of weather across Australia → 56K without missing values → **7,557 days** at 3 stations near Melbourne.
- It rained on 24% of days.

## How I did it
1. **Clean:** drop rows with missing values.
2. **Focus:** keep one area (Melbourne + 2 stations within 18 km), because weather differs by region.
3. **New feature:** season (summer, autumn…) from the date.
4. **Split:** 80% to train, 20% to test, same rain ratio in both.
5. **Pipeline:** scale numbers, turn text categories into 0/1 columns, then a **Random Forest** (many decision trees that vote). Told it to care more about rare rainy days.
6. **Tune:** tried 12 settings × 5 folds = 60 trainings. Best: 100 trees, depth 20.

## Results
- **85% correct**, both in cross-validation and on the test set → no overfitting.
- Always saying "no rain" would already be 76% → the model adds 9 points.
- Dry days: finds 93% of them.
- **Rainy days: catches only 58%.** When it says "rain", it's right 73% of the time.
- Main mistake: missing rainy days (false negatives).

## What I learned
- [[class-imbalance]] — 85% sounds great until you see 76% is free.
- [[precision-vs-recall]] — for a rain warning, missing rain is the worse error.
- [[sklearn-pipeline-columntransformer]] — one pipeline = no data leaks during testing.
- [[realistic-target-framing]] — only use data you'd really have at prediction time.

## Limits & next steps
- Low recall on rain. Fix: lower the decision threshold, or resample rainy days.
- Tuned for accuracy; tuning for recall or F1 fits the goal better (suggestion).
- Dropping all rows with missing values threw away 60% of the data.

## How I explain it (30 sec)
> I built a model that predicts if it rains today near Melbourne from yesterday's weather. With a scikit-learn pipeline and a tuned Random Forest it reaches 85% accuracy. But only 24% of days are rainy, so "always no rain" already scores 76%. Looking deeper, it catches just 58% of rainy days. The lesson: with unbalanced data, accuracy hides the errors that matter; recall tells the real story.
