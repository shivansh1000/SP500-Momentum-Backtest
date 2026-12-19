import pandas as pd

df = pd.read_csv('data/sp500_membership_raw.csv')
df['dlycaldt'] = pd.to_datetime(df['dlycaldt'], dayfirst=True, format = '%d/%m/%Y')
df['mbrstartdt'] = pd.to_datetime(df['mbrstartdt'], dayfirst=True, format = '%d/%m/%Y')
df['mbrenddt'] = pd.to_datetime(df['mbrenddt'], dayfirst=True, format = '%d/%m/%Y')

print(df['dlycaldt'].min())
print(df['dlycaldt'].max())
print(df.shape[0])
print(df.head())

#x = 0
#for i in df['dlycaldt']:
#    if i == pd.Timestamp('01/02/2008'):
#        x+=1
#print(x)

tdc1 = df[df['dlycaldt']==pd.Timestamp('2008-01-02')]
print(tdc1.shape[0])

tdc2 = df[df['dlycaldt']==pd.Timestamp('2016-01-04')]
print(tdc2.shape[0])

tdc3 = df[df['dlycaldt']==pd.Timestamp('2024-01-02')]
print(tdc3.shape[0])

tdc4 = df[df['ticker']=='LEH']
print(tdc4['mbrenddt'].head(1))