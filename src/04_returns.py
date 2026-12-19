import pandas as pd

df = pd.read_csv('data/crsp_monthly_raw.csv')
df['MthCalDt'] = pd.to_datetime(df['MthCalDt'])

mem = pd.read_csv('data/sp500_membership_raw.csv')
lehman_perm = mem[mem['ticker']=='LEH']
print(lehman_perm['permno'].iloc[0])

leh_ret = df[df['PERMNO']==80599]

dupsum = df.duplicated(subset=['PERMNO', 'MthCalDt'], keep=False)
dups = df[dupsum]
sorts = dups.sort_values(['PERMNO','MthCalDt'])
print(sorts.head(10))

dupsum2 = df.duplicated(subset=['PERMNO', 'MthCalDt', 'MthRet']).sum()
print(dupsum2)

dupscleaned = df.drop_duplicates(subset=['PERMNO', 'MthCalDt'])
print(len(dupsum)-dupsum2-len(dupscleaned))

dupscleaned.to_csv('data/crsp_monthly_clean.csv', index=False)