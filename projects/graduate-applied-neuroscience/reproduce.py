"""Reproducible Python companion to 2026 graduate coursework.

Inputs are transcribed from the supplied course workbooks. Influenza
counts are aggregated from the synthetic dataset; diagnostic counts
are from the original contingency tables. The original CFI 605 analyses
were completed in Excel; this companion reproduces them in Python.
"""
import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import curve_fit
from scipy.special import expit

def bayesian_influenza():
    # Columns: municipality, unvaccinated negative/positive,
    # vaccinated negative/positive. No individual identifiers included.
    rows = [
        ("Arecibo",6,3,14,0), ("Bayamón",17,3,40,3),
        ("Caguas",15,2,22,0), ("Carolina",6,1,18,1),
        ("Humacao",7,2,12,1), ("Mayagüez",5,2,11,0),
        ("Ponce",16,1,17,1), ("San Juan",26,4,42,2),
    ]
    df = pd.DataFrame(rows, columns=["municipality","no_negative",
        "no_positive","yes_negative","yes_positive"])
    assert df.iloc[:, 1:].to_numpy().sum() == 300
    a,b,c,d = df.loc[df.municipality == "San Juan"].iloc[0,1:].astype(int)
    prior = (a+b)/(a+b+c+d)
    likelihood = b/(a+b)
    evidence = (b+d)/(a+b+c+d)
    posterior = prior*likelihood/evidence
    assert np.isclose(posterior, b/(b+d))
    print(f"Bayes (synthetic): n={a+b+c+d}, prior={prior:.2%}, posterior={posterior:.2%}")

def reaction_times():
    rt = np.array([
        298,299,326,361,402,249,327,339,374,270,
        379,282,324,352,303,475,336,276,300,255,
        244,374,254,316,304,339,289,327,273,335,
        302,319,321,358,282,312,296,331,347,317,
        380,292,317,281,331,392,288,283,263,327,
        231,520,311,354,296,284,273,303,315,310,
        336,280,259,302,295,345,303,371,338,366,
        276,335,365,352,282,376,356,272,339,259,
        386,296,308,275,311,298,374,342,350,308,
        290,378,407,313,295,493,355,319,368,327
    ])
    mean, sd = rt.mean(), rt.std(ddof=1)
    q1,q3 = np.percentile(rt,[25,75])
    iqr = q3-q1
    z_out = np.sort(rt[np.abs((rt-mean)/sd)>2])
    tukey_out = np.sort(rt[(rt<q1-1.5*iqr)|(rt>q3+1.5*iqr)])
    counts,_ = np.histogram(rt,bins=np.arange(230.5,521,29))
    cumulative = np.cumsum(counts)
    assert cumulative[-1] == len(rt)
    print(f"Reaction times: n={len(rt)}, mean={mean:.2f}, SD={sd:.4f}")
    print("Z-score outliers:", z_out, "Tukey outliers:", tukey_out)
    print("Cumulative frequencies:", cumulative)
    print(f"P(RT>400): normal={stats.norm.sf(400,mean,sd):.2%}, empirical={(rt>400).mean():.2%}")

def sleep_attention():
    pairs = np.array([
        (4.04,63.8),(4.28,64.6),(4.37,64.1),(4.36,63.8),
        (4.79,68),(4.73,72.5),(4.82,67.6),(4.89,66.5),
        (5.18,66.6),(5.23,72),(5.48,75.9),(5.72,69.3),
        (5.61,64),(5.85,62.9),(6,78.9),(6.1,77.4),
        (6.04,80.1),(6.29,87.9),(6.44,78.1),(6.45,77.1),
        (6.61,80.7),(6.66,80),(6.83,85.3),(7.13,85.4),
        (7.25,87.1),(7.27,83.5),(7.47,98),(7.64,87.4),
        (7.74,91.3),(7.79,86),(8.13,86.5),(8.07,78.4),
        (8.36,98),(8.3,81.5),(8.32,88.6),(8.5,96.2),
        (8.72,96.2),(9,95.3),(9.04,98),(8.98,98)
    ])
    fit = stats.linregress(*pairs.T)
    print(f"Sleep/attention: n={len(pairs)}, r={fit.rvalue:.4f}, "
          f"intercept={fit.intercept:.5f}, slope={fit.slope:.5f}, "
          f"prediction at 6.5h={fit.intercept+6.5*fit.slope:.2f}")

def neuronal_response():
    x = np.array([0,.5,1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,7,8,9])
    y = np.array([5.5,4,1,7.3,15.4,20.9,27.7,42.3,60.4,67.4,77.7,84.4,88.1,90.6,96.8,92.4])
    def sigmoid(x,L,k,x0):
        return L*expit(k*(x-x0))
    params,_ = curve_fit(sigmoid,x,y,p0=[100,1,4],bounds=([0,0,-np.inf],[np.inf,np.inf,np.inf]))
    predicted = sigmoid(x,*params)
    sse = np.sum((y-predicted)**2)
    r2 = 1-sse/np.sum((y-y.mean())**2)
    print(f"Neuronal response: L={params[0]:.4f}, k={params[1]:.4f}, x0={params[2]:.4f}, "
          f"RMSE={np.sqrt(sse/len(y)):.4f}, R²={r2:.6f}")

def cardiovascular():
    map_placebo = [101,100,102,96,100,101,99,103,106,99,102,106,95,101,100,103,103,100,101,99]
    map_treatment = [100,102,102,108,103,101,102,107,100,103,106,103,103,106,100,102,105,103,106,101]
    hr_placebo = [74,69,70,72,71,71,70,75,72,68,74,74,70,72,71,70,71,70,72,74]
    hr_treatment = [73,78,78,78,79,75,78,79,75,77,79,78,74,77,76,77,73,77,74,75]
    hr_control = [71,72,68,72,67,70,70,70,71,69,74,72,70,70,75,70,69,73]
    t = stats.ttest_ind(map_placebo,map_treatment,equal_var=False)
    f = stats.f_oneway(hr_placebo,hr_treatment,hr_control)
    print(f"MAP Welch t={t.statistic:.4f}, p={t.pvalue:.6g}")
    print(f"Heart rate ANOVA F(2,55)={f.statistic:.4f}, p={f.pvalue:.6g}")
    for name,group in zip(["MAP placebo","MAP treatment","HR placebo","HR treatment","HR control"],
                          [map_placebo,map_treatment,hr_placebo,hr_treatment,hr_control]):
        mean = np.mean(group)
        low,high = stats.t.interval(.95,len(group)-1,loc=mean,scale=stats.sem(group))
        print(f"{name}: n={len(group)}, mean={mean:.2f}, 95% CI=({low:.2f}, {high:.2f})")

def diagnostic_tests():
    for name,tp,fn,fp,tn in [("A",14,1,35,150),("B",12,3,5,180)]:
        n = tp+fn+fp+tn
        sensitivity = tp/(tp+fn)
        specificity = tn/(tn+fp)
        prior = (tp+fn)/n
        ppv = tp/(tp+fp)
        npv = tn/(tn+fn)
        bayes = sensitivity*prior/(sensitivity*prior+(1-specificity)*(1-prior))
        assert np.isclose(bayes,ppv)
        print(f"Test {name}: n={n}, sensitivity={sensitivity:.2%}, specificity={specificity:.2%}, PPV={ppv:.2%}, NPV={npv:.2%}")

if __name__ == "__main__":
    bayesian_influenza()
    reaction_times()
    sleep_attention()
    neuronal_response()
    cardiovascular()
    diagnostic_tests()
