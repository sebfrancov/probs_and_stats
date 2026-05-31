import numpy as np
from scipy.stats import binom
from probability import df, canceled_ods

# Which one is the X random value range?
x_random_value_range = df['Llamas por quejas al mes'].sort_values().unique()

# X = Complaints clients have made in last month
x = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
# known probs.
known_probs = np.array([0.512, 0.163, 0.145, 0.069, 0.024, 0.0, 0.021, 0.014, 0.010])

# Find probability of x = 6
p_6 = round(1 - np.sum(known_probs), 3)
total_probs = known_probs.copy() # We create a copy unralated to original known_probs that we can edit.
total_probs[5] = p_6

# Find expected value of X
expected_value = round(np.sum(x * total_probs), 3)

# Find Standadr Deviation of X
variance = np.sum((x**2) * total_probs) - (expected_value**2)
standard_deviation = round(np.sqrt(variance), 3)

# If we take 3 random customers out of 30 what are the chances of those clients have canceled their suscribtions?
n = 30
k = 3
p = canceled_ods
probability = round(binom.pmf(k, n, p), 3)


if __name__ == '__main__':
    print(f'X random value range: {x_random_value_range}')
    print(f'Probability of x = 6: {p_6}')
    print(f'X expected value: {expected_value}')
    print(f'X standard Deviation: {standard_deviation}')
    print(f'Out of 30 the chances of taken 3 random customer who has canceled their suscrptions: {probability}')