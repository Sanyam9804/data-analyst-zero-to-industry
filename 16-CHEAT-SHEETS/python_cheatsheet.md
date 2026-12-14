# Python / pandas Cheat Sheet
```python
import pandas as pd, numpy as np, matplotlib.pyplot as plt, seaborn as sns
df = pd.read_csv(path, parse_dates=['date'])      # read_excel / read_json
df.head(); df.shape; df.info(); df.describe(); df.isna().sum(); df.duplicated().sum()
df[df.region == 'North']; df[(df.a > 5) & (df.b.isin(['x','y']))]; df.loc[mask, ['c1','c2']]; df.iloc[:5, :3]
df.sort_values(['a','b'], ascending=[True, False]); df['new'] = df.x * df.y; np.where(cond, 'A', 'B')
df.drop_duplicates(subset=['id']); df.fillna({'col': 0}); df.dropna(subset=['col']); df.rename(columns={...})
pd.to_numeric(s, errors='coerce'); pd.to_datetime(s, errors='coerce'); s.str.strip().str.title(); s.map({...}); s.astype('category')
df.groupby('g').agg(total=('x','sum'), n=('id','nunique')).reset_index(); df.groupby('g').x.transform('sum')
a.merge(b, on='k', how='left', validate='m:1'); pd.concat([a, b]); pd.pivot_table(df, index='r', columns='c', values='v', aggfunc='sum')
df.set_index('date').resample('MS').v.sum(); df.date.dt.year; pd.cut(s, bins, labels); pd.qcut(s, 5, labels=False)
df.to_csv('out.csv', index=False)
sns.histplot(df.x); sns.boxplot(data=df, x='g', y='v'); sns.heatmap(df.corr(numeric_only=True), annot=True); plt.savefig('f.png', dpi=150)
```
Control: `for i, x in enumerate(items)`, `[f(x) for x in xs if c]`, `try/except ValueError`, `with open(p) as f`, `def f(a, b=1): return ...`.
