"""Portfolio adaptation of Oscar Báez Rico's Bayesian.py (NEU 610, 2026).
The default input contains aggregate counts from 300 synthetic records.
Optionally supply the original educational Excel workbook.
"""
import argparse
from pathlib import Path
from math import isclose
import pandas as pd

HERE = Path(__file__).resolve().parent

def load_counts(path, municipality):
    if path.suffix.lower() == ".xlsx":
        df = pd.read_excel(path, sheet_name="Raw_Data")
        subset = df.loc[df["Municipality"] == municipality]
        table = pd.crosstab(subset["Vaccinated"], subset["Influenza_Infection"])
        return table.reindex(index=["No", "Yes"], columns=["Negative", "Positive"], fill_value=0)
    df = pd.read_csv(path)
    rows = df.loc[df["municipality"] == municipality]
    values = rows[["no_negative", "no_positive", "yes_negative", "yes_positive"]].sum()
    a, b, c, d = values
    return pd.DataFrame([[a, b], [c, d]], index=["No", "Yes"], columns=["Negative", "Positive"])

def analyze(table):
    total = table.to_numpy().sum()
    unvaccinated = table.loc["No"].sum()
    positives = table["Positive"].sum()
    both = table.loc["No", "Positive"]
    if min(total, unvaccinated, positives) <= 0:
        raise ValueError("Insufficient counts for the requested conditional probability.")
    prior = unvaccinated / total
    likelihood = both / unvaccinated
    evidence = positives / total
    posterior = likelihood * prior / evidence
    direct = both / positives
    assert isclose(posterior, direct)
    return {"records": int(total), "prior": prior, "likelihood": likelihood,
            "evidence": evidence, "posterior": posterior, "direct": direct}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=HERE / "data" / "influenza_counts.csv")
    parser.add_argument("--municipality", default="San Juan")
    args = parser.parse_args()
    table = load_counts(args.input, args.municipality)
    print(table)
    results = analyze(table)
    print(f"Records: {results['records']}")
    for key in ("prior", "likelihood", "evidence", "posterior", "direct"):
        print(f"{key}: {results[key]:.2%}")
    print("Educational synthetic data only; no clinical or population inference.")

if __name__ == "__main__":
    main()
