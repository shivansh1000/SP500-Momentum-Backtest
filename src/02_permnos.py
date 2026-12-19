import pandas as pd

df = pd.read_csv('data/sp500_membership_raw.csv')

dfprm = df['permno'].unique()

with open('data/permnos.txt', 'w') as f:
    for p in dfprm:
        f.write(str(p)+'\n')

print(len(dfprm))