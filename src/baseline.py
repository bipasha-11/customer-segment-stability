import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.mixture import GaussianMixture
from sklearn.metrics import silhouette_score
from features import COLS

SEED = 42

def fit_edges(s, q=5):
    return s.quantile(np.linspace(0, 1, q + 1)[1:-1]).values

def score(s, edges, reverse=False):
    sc = np.searchsorted(edges, s.values, side='right') + 1
    return (6 - sc) if reverse else sc

def rfm_rule_segments(fit_df, apply_df):
    eR, eF, eM = (fit_edges(fit_df[c]) for c in COLS)
    total = (score(apply_df['Recency'], eR, reverse=True)
             + score(apply_df['Frequency'], eF)
             + score(apply_df['Monetary'], eM))
    return np.digitize(total, [6, 9, 12])

def profile(df, labels, method, k):
    g = df.groupby(labels)
    out = g[COLS].mean().round(1)
    out['customers'] = g.size()
    out['share_pct'] = (100 * out['customers'] / len(df)).round(1)
    out.insert(0, 'segment', out.index)
    out.insert(0, 'k', k)
    out.insert(0, 'method', method)
    return out

if __name__ == '__main__':
    y1 = pd.read_csv('results/rfm_y1.csv', index_col='CustomerID')
    Z1 = StandardScaler().fit_transform(np.log1p(y1[COLS]))
    profiles = [profile(y1, rfm_rule_segments(y1, y1), 'rules', 4)]
    scores = []
    for k in range(3, 7):
        km = KMeans(n_clusters=k, n_init=10, random_state=SEED).fit(Z1)
        gmm = GaussianMixture(n_components=k, n_init=5, random_state=SEED).fit(Z1)
        for name, lab in [('kmeans', km.labels_), ('gmm', gmm.predict(Z1))]:
            scores.append({'method': name, 'k': k, 'seed': SEED,
                           'silhouette': round(silhouette_score(Z1, lab), 3),
                           'inertia': round(km.inertia_) if name == 'kmeans' else None})
            profiles.append(profile(y1, lab, name, k))
    scores.append({'method': 'rules', 'k': 4, 'seed': SEED,
                   'silhouette': round(silhouette_score(Z1, rfm_rule_segments(y1, y1)), 3)})
    pd.DataFrame(scores).to_csv('results/baseline_scores_seed42.csv', index=False)
    pd.concat(profiles).to_csv('results/baseline_segments_seed42.csv', index=False)
    print(pd.DataFrame(scores).to_string(index=False))
    print(pd.concat(profiles).to_string(index=False))
