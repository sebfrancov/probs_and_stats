from probability import df

# What is the mean on random value missed calls?
missed_calls_mean = round(df['Llamadas caídas'].mean(), 3)

# What is sample variance on random value time average calls to other providers?
sample_variance = round(df['Duración promedio llamadas a otros operadores'].var(), 3)

# What is the mode value in random value missed calls?
mode_missed_calls = df['Llamadas caídas'].mode()[0]

# Median on total data consume
median_download_consume = df['Consumo  total de datos'].median()

# What is the maximum likelihood estimator on average speed upload in  exponential's distribution with lambda parameter?
speed_upload_mean = df['Velocidad promedio carga'].mean()
maximum_likelihood_estimator = round(1 / speed_upload_mean, 3)

# What is the maximum likelihood estimator on canceled suscription in Bernoulli's distribution with p paramter?
canceled_suscription_mean = round(df['Cancelación suscripción'].mean(), 3)

if __name__ == '__main__':
    print(f'Missed calls mean: {missed_calls_mean}')
    print(f'Sample variance on average time calls to other cell providers: {sample_variance}')
    print(f'Mode on missed calls: {mode_missed_calls}')
    print(f'Median download data consume: {median_download_consume}')
    print(f'Maximum likelihood estimator on average speed upload in exponential distribution with lambda parameter: {maximum_likelihood_estimator}')
    print(f'Maximum likelihood estimator on canceled suscription in Bernoulli distribution with p paramter: {canceled_suscription_mean}')