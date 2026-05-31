import pandas as pd

df = pd.read_excel('Telecomunicaciones.xlsx')
df.to_csv('Telecomunicaciones_csv.csv')

# What are the odds of a random choice being a suscription canceled?
total_count = len(df)

canceled_count = df[df['Cancelación suscripción'] == 1]
total_canceled_count = len(canceled_count)
canceled_ods = round(total_canceled_count / total_count, 3)

# What are the odds of a random choice to get at least 5 misscalls and more than 3 complaints?
missed_calls_complaints = df[(df['Llamadas caídas'] >= 5) & (df['Llamas por quejas al mes'] >= 3)]
missed_calls_complaints_count = len(missed_calls_complaints)
missed_complaint_odds = round(missed_calls_complaints_count / total_count, 3)

#What are the odds of  havinng 'Mango' as second choice provider?
mango_as_second_choice = df[df['Competidor favorito'] == 'Mango']
second_choice_count = len(mango_as_second_choice)
odds_mango_as_second_choise = round(second_choice_count / total_count, 3)

# What are the odds of a random choice to being '3G' their favorite network.
favorite_network3G_given_cancelation = df[(df['Tipo de red preferida'] == '3G') & (df['Cancelación suscripción'] == 1)]
favorite_network_count = len(favorite_network3G_given_cancelation)
odds_favorite_network3G = round(favorite_network_count / total_canceled_count,3)

if __name__ == '__main__':
    print(f'Odds of a random choice being a subscription canceld: {canceled_ods}')
    print(f'Odds of a random choice to get at least 5 misscalls and more than 3 complaints: {missed_complaint_odds}')
    print(f'Odds of mango to be a second provider choice: {odds_mango_as_second_choise}')
    print(f'odds of 3G being favorite network given cancelation: {odds_favorite_network3G}')
    #print(df.info())

