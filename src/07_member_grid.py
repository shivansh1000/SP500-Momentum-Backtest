import pandas as pd

df = pd.read_csv('data/sp500_membership_raw.csv')
df['dlycaldt'] = pd.to_datetime(df['dlycaldt'], dayfirst=True, format='%d/%m/%Y' )
df['Year-Month'] = df['dlycaldt'].dt.to_period('M')

df_grp = df.groupby('Year-Month')['dlycaldt'].transform('max')

grouped = df[df['dlycaldt']==df_grp].copy()

grouped['member'] = True
member = pd.pivot(grouped, index='Year-Month', columns='permno', values='member').notna()

stints = pd.read_csv('data/sp500_stints.csv')
missing = set(stints['permno']) - set(member.columns)

member.to_csv('data/member_grid.csv')

print(len(missing))
print(stints[stints['permno'].isin(missing)])

print(member.loc['2008-08', 80599])
print(member.loc['2008-09', 80599])