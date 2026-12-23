import pandas as pd

df = pd.read_csv('data/crsp_monthly_clean.csv')
df['MthCalDt'] = pd.to_datetime(df['MthCalDt'])

per = df[(df['PERMNO']==10078) & ('2004-01-01'<=df['MthCalDt']) & (df['MthCalDt']<='2004-11-30')]
print(len(per))
print(round((per['MthRet']+1).prod() - 1,6))