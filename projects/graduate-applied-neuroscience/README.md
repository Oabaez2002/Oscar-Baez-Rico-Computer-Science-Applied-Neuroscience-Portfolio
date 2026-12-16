# Graduate Academic Projects — Applied Neuroscience

**Universidad del Sagrado Corazón | 2026 | CFI 605 (Statistics) and NEU 610 (Neuroscience and Human Cognition)**

Selected graduate coursework by Oscar Báez Rico connecting statistical analysis, scientific computing and neuroscience. The original assignments used Microsoft Excel and Python/Pandas. The [Python companion](reproduce.py) is a newly prepared reproducibility aid using numerical inputs extracted from the original coursework; it is not presented as the original submitted script.

## Portfolio materials

- [Analytical reports](analytical-reports.md): research questions, methods, numerical results, limitations, and original source-file mapping.
- [Bayesian analysis](bayesian_analysis.py): portable adaptation of the original NEU 610 Python script.
- [Original coursework files](originals/): all nine original submissions and supporting files, including four Word reports, four Excel workbooks and the original Python script, preserved byte-for-byte. Use the portable adaptation for reproducibility; the original script retains its machine-specific workbook path. Corrections are documented separately.
- [Influenza dataset (aggregate CSV)](data/influenza_counts.csv): verified counts from the 300 synthetic records, without individual identifiers or age categories.
- [Reproduction script](reproduce.py): recalculates the six analyses.

## Project summaries

| Project | Methods | Selected results |
| --- | --- | --- |
| Bayesian influenza and vaccination analysis (NEU 610) | Python, Pandas, Bayes' theorem, contingency tables | 300 synthetic records, including 74 in San Juan; 4 of 6 positive cases were unvaccinated (66.67%) |
| Neuronal stimulus-response modeling (CFI 605) | Three-parameter sigmoid, nonlinear least squares, Excel Solver, RMSE, R² | 16 observations; in-sample R² = 0.9961, RMSE = 2.23 percentage points |
| Sleep and sustained attention (CFI 605) | Pearson correlation, simple linear regression, interpolation | 40 records; r = 0.9015; estimated attention score at 6.5 hours = 79.30 |
| Visual reaction-time analysis (CFI 605) | Descriptive statistics, normal distribution, z-scores, Tukey IQR rule | 100 trials; mean = 323.18 ms; three outliers (475, 493, 520 ms); normal tail 5.81% vs empirical 5% above 400 ms |
| Cardiovascular statistical analysis (CFI 605) | Welch's t-test, one-way ANOVA, 95% confidence intervals | Mean arterial pressure: p = 0.00745; heart rate: corrected F(2,55) = 49.35, p = 5.32 × 10⁻¹³ |
| Diagnostic-test evaluation (CFI 605) | Sensitivity, specificity, predictive values, Bayesian updating | 200 records; test A sensitivity = 93.33%; test B specificity = 97.30% and PPV = 70.59% |

## Reproduce the calculations

From this directory, with Python 3 installed:

```bash
python -m pip install -r requirements.txt
python reproduce.py
```

To run the dedicated Bayesian workflow, use `python bayesian_analysis.py`. It reads the bundled CSV by default. To use the original workbook, run `python bayesian_analysis.py --input /path/to/workbook.xlsx` (requires `openpyxl`). The original script's machine-specific file path has been removed.

Inputs for the companion script are embedded for portability. Influenza counts are aggregated from the original synthetic educational workbook (no person identifiers or age categories are included); diagnostic-test inputs are aggregate contingency counts. Reaction times, sleep/attention pairs, neuronal response pairs and cardiovascular group values come from the original worksheets.

## Interpretation and limitations

- The influenza dataset was generated with ChatGPT for educational purposes. The posterior describes the simulated records, not actual residents or vaccine effectiveness. It is conditional on a positive result and San Juan membership, not the reverse probability. The direct count verifies arithmetic, not population validity.
- The neuronal fit is a continuous nonlinear response model, not a binary logistic classifier. In-sample R² and RMSE do not demonstrate generalization to new observations.
- Sleep and attention correlation does not establish causation; predictions outside the measured sleep range may be invalid.
- The cumulative frequency calculation is corrected to be nondecreasing and end at 100. The cardiovascular ANOVA was recalculated using all 58 heart-rate observations; the original report's ANOVA degrees of freedom did not match the group sizes. ANOVA alone does not identify which pairs differ or establish clinical significance.
- These are academic exercises, not published research, clinical trials conducted by the author, or validated clinical tools. No real patient data are represented by the influenza simulation.

[Return to portfolio](../../README.md)
