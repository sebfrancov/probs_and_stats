from probability import df
import numpy as np
import scipy.stats as stats


# 1. The average duration of calls to the same operator can be modeled as a random variable X with a N(μ, σ²) distribution, where σ² is unknown. The 95% confidence interval for the mean, μ, of the random variable X is equal to:

sample_1 = df['Duración promedio llamadas al mismo operador'].dropna()

#Parameters
confidence_level_1 = 0.95
n_1 = len(sample_1)
sample_mean = np.mean(sample_1)
degrees_of_freedom_1 = n_1 - 1
sem = stats.sem(sample_1)

# Variance
sample_variance_1 = np.var(sample_1, ddof=1)

confidence_interval_1 = stats.t.interval(confidence=confidence_level_1 , df=degrees_of_freedom_1, loc=sample_mean, scale=sem)

# 2. The average duration of calls to other operators can be modeled as a random variable, X, with a N(μ, σ²) distribution. The 95% confidence interval for the variance σ² for the random variable X is equal to:

sample_2 = df['Duración promedio llamadas a otros operadores'].dropna()

#Parameters
confidence_level_2 = confidence_level_1
n_2 = len(sample_2)
sample2_mean = np.mean(sample_2)
degrees_of_freedom_2 = n_2 - 1
alpha_2 = 1 - confidence_level_2

#Variance
sample_variance_2 = np.var(sample_2, ddof=1)

#Chi-squared values
chi2_lower = stats.chi2.ppf(alpha_2 / 2, degrees_of_freedom_2)
chi2_upper = stats.chi2.ppf(1 - alpha_2 / 2, degrees_of_freedom_2)

#Confidence interval formula for variance
lower_interval_2 = (degrees_of_freedom_2 * sample_variance_2) / chi2_upper
upper_interval_2 = (degrees_of_freedom_2 * sample_variance_2) / chi2_lower

# 3. The 90% confidence interval for the ratio between the variances of the average duration of calls to the same operator, and the average duration of calls to other operators, , is equal to:

#Parameters

#degrees_of_freedom_1
#degrees_of_freedom_2
#sample_variance_1
#sample_variance_2
confidence_level_3 = 0.90
alpha_3 = 1 - confidence_level_3

# Variance Ratio
variance_ratio = sample_variance_1 / sample_variance_2

# Find F distribution critical values.
f_critical_lower = stats.f.ppf(1 - alpha_3 / 2, degrees_of_freedom_1, degrees_of_freedom_2)
f_critical_upper = stats.f.ppf(1 - alpha_3 / 2, degrees_of_freedom_2, degrees_of_freedom_1)

#Confidence Interval limits.
lower_interval_3 = variance_ratio / f_critical_lower
upper_interval_3 = variance_ratio * f_critical_upper

if __name__ == '__main__':
 print(f'1. {confidence_interval_1[0]:.3f}, {confidence_interval_1[1]:.3f}')
 print(f'2. {lower_interval_2:.3f}, {upper_interval_2:.3f}')
 print(f'3. {lower_interval_3:.3f}, {upper_interval_3:.3f}')