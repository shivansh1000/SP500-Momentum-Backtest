import pandas as pd

df = pd.read_csv('data/sp500_membership_raw.csv')

stints = df.drop_duplicates(subset=['permno', 'mbrstartdt']).copy()
stints['mbrstartdt']=pd.to_datetime(stints['mbrstartdt'], dayfirst=True, format='%d/%m/%Y')
stints['mbrenddt']=pd.to_datetime(stints['mbrenddt'], dayfirst=True, format='%d/%m/%Y')

start_year = stints['mbrstartdt'].dt.year

count_per_year = start_year.value_counts().sort_index()
print(count_per_year[count_per_year.index>=2005])
print(round(count_per_year[count_per_year.index>=2005].mean(),2))

stints_out = stints[['permno', 'ticker', 'mbrstartdt', 'mbrenddt']]
stints_out.to_csv('data/sp500_stints.csv', index = False)

print(len(stints_out))