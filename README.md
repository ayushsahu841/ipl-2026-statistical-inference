## Project Information

**Course Project:** Statistical Inference

**Institution:** IIT Kharagpur

**Team Size:** 3 Members

**Data Coverage:** IPL 2026 season data collected up to mid-season (through the date of analysis).

This project applies classical statistical inference techniques to analyze team and player performance, test cricket-related hypotheses, and explore predictive indicators using IPL 2026 match data.

# IPL 2026 Statistical Inference Analysis

A course project completed as part of the Statistical Inference curriculum(sem 4) at IIT Kharagpur.

The project analyzes IPL 2026 match and player statistics using hypothesis testing, confidence intervals, regression analysis, and exploratory data analysis. The study is based on data available up to the midpoint of the IPL 2026 season.


## Overview

This project applies statistical inference techniques to IPL 2026 match data to evaluate common cricket hypotheses and identify factors influencing team success.

The analysis covers:

- One-sample Z-tests
- One-sample and two-sample t-tests
- Paired t-tests
- Chi-square tests
- F-tests
- Exact Binomial and Poisson tests
- Linear Regression
- Likelihood Ratio Testing
- Team Ranking and Winner Prediction

---

## Dataset

| File | Description |
|--------|------------|
| matches.csv | Match-level information |
| innings_summary.csv | Innings scores |
| batting_stats.csv | Batting performance |
| bowling_stats.csv | Bowling performance |
| squads.csv | Player metadata |
| venues.csv | Venue information |
| points_table.csv | Team standings |
| deliveries.csv | Ball-by-ball statistics |

---

## Mathematical Formulation

## Mathematical Formulation

### One-Sample Z-Test

**Null Hypothesis (H₀):** μ = μ₀

**Alternative Hypothesis (H₁):** μ ≠ μ₀

**Test Statistic:**

Z = (X̄ − μ₀)/(σ/√n)

---

### Welch Two-Sample t-Test

**H₀:** μ₁ = μ₂

**H₁:** μ₁ ≠ μ₂

---

### Chi-Square Variance Test

**Test Statistic:**

χ² = (n − 1)S²/σ₀²

---

### Linear Regression

**Model:**

Y = β₀ + β₁X + ε

**H₀:** β₁ = 0

**H₁:** β₁ ≠ 0

---

## Results

Key findings include:

- First innings scores significantly exceed historical baselines.
- Elite batsmen maintain strike rates above 140.
- Toss outcome shows no statistically significant effect.
- Venue capacity does not significantly improve run prediction.
- Rajasthan Royals emerge as the strongest championship contender.

---

## Installation

bash git clone https://github.com/<username>/ipl-2026-statistical-inference.git  cd ipl-2026-statistical-inference  pip install -r requirements.txt 

## Run

bash python main.py 

## Technologies

- Python
- Pandas
- NumPy
- SciPy
- Statsmodels
- Matplotlib
- Seaborn

## Team

- Ayush Kumar Sahu
- Sharda Saw
- Yashika Shivhare

Mathematics & Computing
Indian Institute of Technology Kharagpur