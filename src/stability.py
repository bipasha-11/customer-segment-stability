import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.mixture import GaussianMixture
from sklearn.metrics import adjusted_rand_score
from features import COLS
from baseline import rfm_rule_segments, SEED

K, B, FRAC = 4, 100, 0.8

y1 = pd.read_csv('results/rfm_y1.csv', index_col='CustomerID')
Z = StandardScaler().fit_transform(np.log1p(y1[COLS]))

km = lambda seed: KMeans(n_clusters=K, n_init=10, random_state=seed)
gm = lambda seed: GaussianMixture(n_components=K, n_init=5, random_state=seed)

base_km = km(SEED).fit(Z).predict(Z)
base_gm = gm(SEED).fit(Z).predict(Z)
base_rules = rfm_rule_segments(y1, y1)

rng = np.random.default_rng(SEED)
rows = []
for b in range(B):
    idx = rng.choice(len(Z), size=int(FRAC * len(Z)), replace=False)
    rows.append({
        'run': b,
        'rules': adjusted_rand_score(base_rules, rfm_rule_segments(y1.iloc[idx], y1)),
        'kmeans': adjusted_rand_score(base_km, km(b).fit(Z[idx]).predict(Z)),
        'gmm': adjusted_rand_score(base_gm, gm(b).fit(Z[idx]).predict(Z)),
    })
res = pd.DataFrame(rows)
res.to_csv('results/stability_ari_k4_seed42.csv', index=False)
print(res[['rules', 'kmeans', 'gmm']].agg(['mean', 'std', 'min']).round(3))
