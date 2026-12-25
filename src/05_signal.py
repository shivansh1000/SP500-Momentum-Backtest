import pandas as pd
import numpy as np

df = pd.read_csv('data/crsp_monthly_clean.csv')
df['MthCalDt'] = pd.to_datetime(df['MthCalDt'])

df["Year-Month"] = df['MthCalDt'].dt.to_period('M')

df_new = pd.pivot(df, index='Year-Month', columns='PERMNO', values='MthRet')

growth = df_new+1
signal = growth.rolling(11).apply(np.prod, raw=True).shift(1) - 1
signal.to_csv('data/signal_grid.csv')
print(signal.iloc[9:13, :3])

df_new.to_csv('data/returns_grid.csv')