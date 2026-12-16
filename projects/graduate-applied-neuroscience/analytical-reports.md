# Graduate coursework — analytical reports

Oscar Báez Rico | Universidad del Sagrado Corazón | 2026

This portfolio edition summarizes the original coursework and makes the analysis accessible in English. It is an adaptation, not a verbatim submission. The original assignments were completed in Excel or Python; the Python companion is a later reproducibility aid. All examples are educational, not clinical studies conducted by the author.

## 1. Bayesian influenza and vaccination analysis (NEU 610)

**Question:** In the simulated San Juan subset, what is the probability of being unvaccinated given a positive influenza result?

**Workflow:** Import the Excel workbook with Pandas; filter by municipality; build a vaccination-by-influenza contingency table; compute the prior, likelihood and evidence probability; apply Bayes' theorem and verify the posterior against the direct count.

| Vaccination | Negative | Positive | Total |
| --- | ---: | ---: | ---: |
| No | 26 | 4 | 30 |
| Yes | 42 | 2 | 44 |
| Total | 68 | 6 | 74 |

- Prior: 30/74 = 40.54%
- Likelihood: 4/30 = 13.33%
- Evidence probability: 6/74 = 8.11%
- Posterior: (4/30 × 30/74) / (6/74) = 4/6 = 66.67%

The result describes only the synthetic data, originally generated with ChatGPT (300 records across eight municipalities). It does not estimate vaccine effectiveness, represent actual San Juan residents, or support causal inference. Only six positive cases are present in the subset. The calculation uses empirical conditional probabilities, not a Bayesian parameter model.

[Portable analysis](bayesian_analysis.py) · [Aggregate CSV](data/influenza_counts.csv)

## 2. Visual reaction time (CFI 605)

Analyzed 100 visual reaction-time trials using frequency distributions, a histogram, boxplot, normal approximation and two outlier criteria.

- Mean: 323.18 ms; sample SD: 48.9069 ms.
- Both absolute z-score > 2 and Tukey's IQR rule identify 475, 493 and 520 ms as outliers.
- The fitted normal tail above 400 ms is approximately 5.81%, compared with the empirical 5%.
- Corrected cumulative frequencies: 7, 23, 52, 73, 89, 96, 97, 97, 98, 100. The original ogive plotted incorrect values; a cumulative count must be nondecreasing.

## 3. Sleep duration and sustained attention (CFI 605)

Used 40 paired observations to study the linear association between prior-night sleep and sustained-attention scores.

- Pearson r = 0.9015.
- Fitted line: attention = 34.81278 + 6.84358 × sleep hours.
- Interpolation at 6.5 hours: 79.30 points.
- Extrapolation to 12 hours exceeds the 100-point score scale; the linear model should not be applied outside its observed domain without validation. Correlation does not demonstrate causation.

## 4. Nonlinear neuronal response modeling (CFI 605)

Fit a continuous three-parameter sigmoid to 16 stimulus intensity/response pairs by minimizing the sum of squared residuals in Excel.

`response = L / (1 + exp(-k * (intensity - x0)))`

| Parameter / metric | Estimate |
| --- | ---: |
| Asymptotic response L | 94.2711% |
| Transition rate k | 1.1390 |
| Half-response intensity x0 | 3.6368 |
| RMSE | 2.2284 percentage points |
| R² | 0.9961 |

These are in-sample fit metrics; predictive validity requires new observations and residual diagnostics. This is nonlinear least-squares curve fitting, not binary logistic regression.

## 5. Cardiovascular statistics (CFI 605)

Compared course-provided placebo, Prolepto and control measurements using descriptive statistics, confidence intervals and inferential tests.

| Outcome / group | n | Mean |
| --- | ---: | ---: |
| Mean arterial pressure, placebo | 20 | 100.85 mmHg |
| Mean arterial pressure, Prolepto | 20 | 103.15 mmHg |
| Heart rate, placebo | 20 | 71.50 bpm |
| Heart rate, Prolepto | 20 | 76.50 bpm |
| Heart rate, control | 18 | 70.72 bpm |

Welch's two-sided t-test for pressure yielded p = 0.00745. The original heart-rate ANOVA used inconsistent degrees of freedom. Recalculation with all 58 observations yields F(2,55) = 49.35, p ≈ 5.32 × 10⁻¹³. ANOVA alone cannot identify specific pairwise differences, and statistical significance does not establish clinical significance or drug safety.

## 6. Diagnostic test performance (CFI 605)

Compared two diagnostic tests on the same 200 course-provided records, with 15 positives and 185 negatives by reference status.

| Metric | Test A | Test B |
| --- | ---: | ---: |
| Sensitivity | 93.33% | 80.00% |
| Specificity | 81.08% | 97.30% |
| Positive predictive value | 28.57% | 70.59% |
| Negative predictive value | 99.34% | 98.36% |

Calculated contingency-table measures, probability trees and Bayesian posterior probabilities. Test A was more sensitive and Test B more specific in the supplied data. The predictive values depend on prevalence; these are coursework results, not a validated clinical recommendation.

## Source materials supplied by the author

| Original file | Portfolio use |
| --- | --- |
| Bayesian_Analysis_San_Juan.docx | Case study, interpretation and limitations |
| Bayesian.py | Basis of the portable Bayesian script |
| Puerto_Rico_Influenza_Vaccination_Bayes_Raw_Dataset.xlsx | Aggregate synthetic data |
| Ejercicio de Analisis 2.docx; Ejercicio_de_Analisis 2.xlsx | Reaction time, attention, sigmoid model |
| Analisis Estadistico (Trabajo final).docx; Analisis Estadistico .xlsx | Cardiovascular analysis |
| Ejercicio de analisis.docx; Ejercicio de Análisis CFI-605_Datos.xlsx | Diagnostic test comparison |

[Graduate projects overview](README.md) · [Reproduction script](reproduce.py)
