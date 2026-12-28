import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.mixture import GaussianMixture
from features import COLS
from baseline import rfm_rule_segments, SEED

K = 4
y1 = pd.read_csv('results/rfm_y1.csv', index_col='CustomerID')
y2 = pd.read_csv('results/rfm_y2.csv', index_col='CustomerID')

# Everything is fitted on year 1 only
scaler = StandardScaler().fit(np.log1p(y1[COLS]))
Z1 = scaler.transform(np.log1p(y1[COLS]))
returning = y1.index.intersection(y2.index)
Z2 = scaler.transform(np.log1p(y2.loc[returning, COLS]))
km = KMeans(n_clusters=K, n_init=10, random_state=SEED).fit(Z1)
gmm = GaussianMixture(n_components=K, n_init=5, random_state=SEED).fit(Z1)

labels = {
    'rules': (rfm_rule_segments(y1, y1), rfm_rule_segments(y1, y2.loc[returning])),
    'kmeans': (km.predict(Z1), km.predict(Z2)),
    'gmm': (gmm.predict(Z1), gmm.predict(Z2)),
}
Z1 = pd.DataFrame(Z1, index=y1.index, columns=COLS)
Z2 = pd.DataFrame(Z2, index=returning, columns=COLS)

rows, tables = [], []
for name, (a, b) in labels.items():
    s1 = pd.Series(a, index=y1.index)
    s2 = pd.Series(b, index=returning)
    print(f'\n{name}: {(s1[returning] != s2).mean():.1%} of returning customers changed segment')
    t = pd.crosstab(s1[returning], s2, normalize='index').round(3)
    print(t)
    tables.append(t.stack().rename('share').reset_index().set_axis(['year1', 'year2', 'share'], axis=1).assign(method=name))
    for s in sorted(s1.unique()):
        ids = returning[s1[returning] == s]
        rows.append({'method': name, 'segment': s, 'customers_y1': int((s1 == s).sum()),
                     'returning': len(ids),
                     'retention': round(len(ids) / (s1 == s).sum(), 3),
                     'stay_share': round((s2[ids] == s).mean(), 3),
                     'profile_shift': round(np.linalg.norm(Z2.loc[ids].mean() - Z1.loc[ids].mean()), 3)})
drift = pd.DataFrame(rows)
print(f'\nOverall retention: {len(returning) / len(y1):.1%}')
print(drift.to_string(index=False))
drift.to_csv('results/drift_k4_seed42.csv', index=False)
pd.concat(tables).to_csv('results/transitions_k4_seed42.csv', index=False)
