import pandas as pd

signal = pd.read_csv('data/signal_grid.csv', index_col=0)
member = pd.read_csv('data/member_grid.csv', index_col=0).reindex(columns=signal.columns, fill_value=False)
rets =  pd.read_csv('data/returns_grid.csv', index_col=0)

months = list(signal.index)
start = months.index('2004-12')
end = months.index('2016-11')
result = []

for i in range(start, end + 1):

    t = months[i]
    nxt = months[i+1]

    elig = member.loc[t] & signal.loc[t].notna()
    scores = signal.loc[t][elig]
    cutoff = scores.quantile(0.9)
    top = scores[scores>=cutoff].index
    port = rets.loc[nxt, top].mean()
    bench = rets.loc[nxt, scores.index].mean()

    result.append({'month': nxt, 'port': port, 'bench': bench})

bt = pd.DataFrame(result)
print(len(bt))
print(bt.head())

bt.to_csv('data/bt_insample.csv', index=False)

