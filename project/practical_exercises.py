import numpy as np
import scipy.stats as stats

#CONFIDENCE INTERVAL.
# 1.
#n
weights = [506, 508, 499, 503, 504, 510, 497, 512, 514, 505, 493, 496, 506, 502, 509, 496]

#Parameters
confidence_level = 0.90
standard_deviation = 5.0
n = len(weights)
sample_mean = np.mean(weights)

# z calculation
sem_z = standard_deviation / np.sqrt(n)

# Calculation.
confidence_interval = stats.norm.interval(confidence= confidence_level, loc=sample_mean, scale=sem_z)

#2.
#n
mg_aspirin = [98, 102, 104, 98, 100, 102, 96]

#Parameters
mg_confidence_level = 0.95
mg_df = len(mg_aspirin) - 1
mg_sample_mean = np.mean(mg_aspirin)

# stats.sem automatically calculates the sample standard deviation divided by de square root of n
mg_sem = stats.sem(mg_aspirin)

mg_confidence_interval = stats.t.interval(confidence=mg_confidence_level, df=mg_df, loc=mg_sample_mean, scale=mg_sem)

#3.
#n
diameter = [3.01, 3.05, 2.99, 2.99, 3.00, 3.02, 2.98, 2.99, 2.97, 2.97, 3.02, 3.01]

#Parameters
diameter_confidence = 0.99
diameter_df = len(diameter) - 1
diameter_sample_mean = np.mean(diameter)
alpha = 1 - diameter_confidence

#Sample variance (ddof=1 unsures n-1 is used)
diameter_variance = np.var(diameter, ddof=1)

#Chi-squared critical values
chi2_lower = stats.chi2.ppf(alpha / 2, diameter_df)
chi2_upper = stats.chi2.ppf(1-alpha / 2, diameter_df)

#Confidence interval formulas for variance
lower_bound = (diameter_df * diameter_variance) / chi2_upper
upper_bound = (diameter_df * diameter_variance) / chi2_lower




#HYPOTHESYS PROOF.
#1.
data = np.array([98, 102, 104, 98, 100, 102, 96])
null_mean = 99
n = len(data)

sample_mean_hp_1 = np.mean(data)
sample_std_hp_1 = np.std(data, ddof=1) # ddof=1 ensures the calculation of the sample standard deviation (S)

#Perform one-sample and t-test
test_statistic, p_value = stats.ttest_1samp(data, popmean=null_mean)

if __name__ == '__main__':
    #print(f'1. {confidence_interval[0]:.1f}, {confidence_interval[1]:.1f}')
    #print(f'2. {mg_confidence_interval[0]:.2f}, {mg_confidence_interval[1]:.2f}')
    #print(f'3. {lower_bound:.6f}, {upper_bound:.6f}')
    print('----------------------------------------')
    print('1.')
    print(f'Test Statics(EP): {test_statistic:.3f}')
    print(f'P-value: {p_value:.4f}')