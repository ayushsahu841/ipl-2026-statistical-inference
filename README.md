# IPL 2026 Statistical Inference & Winner Prediction

A rigorous statistical analysis of IPL 2026 match and player performance data using classical inferential statistics, hypothesis testing, regression analysis, and predictive ranking models.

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

### One-Sample Z-Test

[
H_0:\mu = \mu_0
]

[
H_1:\mu \neq \mu_0
]

[
Z = \frac{\bar X - \mu_0}{\sigma/\sqrt{n}}
]

---

### Welch Two-Sample t-Test

[
H_0:\mu_1=\mu_2
]

[
H_1:\mu_1\neq\mu_2
]

---

### Chi-Square Variance Test

[
\chi^2=\frac{(n-1)S^2}{\sigma_0^2}
]

---

### Linear Regression

[
Y=\beta_0+\beta_1X+\varepsilon
]

Hypothesis:

[
H_0:\beta_1=0
]

[
H_1:\beta_1\neq0
]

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

## Author

Ayush Kumar Sahu
Mathematics & Computing
Indian Institute of Technology Kharagpur