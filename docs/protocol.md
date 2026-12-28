# Test protocol (draft, pending Smrithi's review)

## 1. Data and windows
UCI Online Retail II (CC BY 4.0). Cleaning rules: docs/cleaning_log.md.
Y1: 1 Dec 2009 to 30 Nov 2010. Y2: 1 Dec 2010 to 30 Nov 2011. Later transactions are excluded.

## 2. Customer groups
Returning (both windows): 2,708. Non-returning (Y1 only): 1,531. New (Y2 only): 1,585.
Movement is measured on returning customers only.

## 3. No-leakage rules
- Log transform, then a scaler fitted on Y1 only.
- RFM thresholds, k and all models are fitted on Y1 only.
- Y2 customers are only transformed and assigned. Nothing is refitted on Y2.
- Recency is measured from 1 Dec 2010 (Y1) and 1 Dec 2011 (Y2).
- Resampling uses Y1 only.

## 4. Methods
RFM rules, K-means (n_init=10) and Gaussian mixture model. Segments: 3 to 6. Seed: 42.

## 5. Metrics
- ARI: draw 100 bootstrap samples of Y1 customers, refit on each, assign all Y1 customers, and compare with the original labels. Report mean and standard deviation. Target for K-means: at least 0.8.
- Silhouette: on scaled Y1 features.
- Retention: share of Y1 customers who buy in Y2, overall (63.9%) and by segment.
- Segment change: share of returning customers whose Y2 segment differs from Y1.
- Stay share: for each Y1 segment, share of its returning customers still in it in Y2.
- Profile shift: for the returning customers of each Y1 segment, the Euclidean distance between their mean scaled RFM in Y1 and in Y2.

## 6. Checks
Report segment sizes and flag any under 5% of customers. Report results for every k from 3 to 6.

## 7. Ablation
With and without the log transform. With and without large buyers (Y1 spend above the Y1 99th percentile). k from 3 to 6.

## 8. Error analysis
Check whether customers who change segment are near a boundary, buy infrequently or bought only once.

## 9. Reproducibility
Seed 42, versions in requirements.txt, data downloaded 28 December 2026, outputs saved in results/.