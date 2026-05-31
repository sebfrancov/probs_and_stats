import numpy as np
from scipy.stats import norm, expon
from probability import df

# If the random value of mean call duration (in seconds) follows a distribution N(m=202.17, var=5436) what are the odds of this call duration be in between 100 and 300 seconds?
mu = 202.17
var = 5436
sd = np.sqrt(var)
z_100 = round((100-mu) / sd, 3)
z_300 = round((300-mu) / sd, 3)

prob_100 = norm.cdf(z_100)
prob_300 = norm.cdf(z_300)

answer = round(prob_300 - prob_100, 3)

# If the random value of mean upload speed (MB/s) follows an exponential distribution (landa = 0.17) what are the odds on the mean upload speed of client's movil device been less tan 15MB/s

prob_under_15 = round(expon.cdf(15, scale = 1/0.17), 3)

if __name__ == '__main__':
    print(answer)
    print(prob_under_15)