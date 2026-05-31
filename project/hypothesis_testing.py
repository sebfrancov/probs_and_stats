from probability import df
import numpy as np
import scipy.stats as stats

operator_1_calls = df["Duración promedio llamadas al mismo operador"].dropna()
operator_2_calls = df["Duración promedio llamadas a otros operadores"].dropna()

#1.
#Perform Welch's t-test (equal_var=False)
test_statistics, p_value = stats.ttest_ind(
    operator_1_calls,
    operator_2_calls,
    equal_var=False #Variance is assumed to be unequal
)

#Decision Rule
alpha = 0.05

#2.
n = len(operator_1_calls)
degrees_of_freedom = n-1
sample_variance = operator_1_calls.var(ddof=1) # s**2

null_variance = 4345
alpha = 0.05

ts = (degrees_of_freedom * sample_variance) / null_variance # Test Statistic

critical_value = stats.chi2.ppf(alpha, df=degrees_of_freedom)

if __name__ == "__main__":
    print(f"Welch's Test Statistic: {test_statistics:.3f}")
    print(f"Probabilistic Values: {p_value:.4f}")
    if p_value < alpha:
        print("1. Decision: Rejected the Null Hypothesis H0")
    else: 
        print("1. Decision: Fail to reject Null Hypothesis H0")
    print("-------------")
    print(f"Test Statistic: {ts:.3f}")
    print(f"Critical value: {critical_value:.3f}")
    if ts < critical_value:
        print("2. Decision: Rejected the Null Hypothesis H0")
    else:
        print("2. Decision: Fail to reject Null Hypothesis H0")