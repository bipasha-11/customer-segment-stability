# Cleaning log

Source: UCI Online Retail II. Script: sql/01_clean.sql

| Step | Rows removed | Rows left |
|---|---|---|
| Raw rows | | 1,067,371 |
| Exact duplicates | 34,335 | 1,033,036 |
| Missing customer ID | 235,151 | 797,885 |
| Cancellations (invoice starts with C) | 18,390 | 779,495 |
| Quantity <= 0 | 0 | 779,495 |
| Price <= 0 | 70 | 779,425 |
| Non-product stock codes | 2,848 | 776,577 |
| After 30 Nov 2011 | 16,964 | 759,613 |

Rules are applied in this order, so each removed row is counted once.

## Result

| Window | Dates | Rows | Customers |
|---|---|---|---|
| Y1 | 1 Dec 2009 to 30 Nov 2010 | 385,427 | 4,239 |
| Y2 | 1 Dec 2010 to 30 Nov 2011 | 374,186 | 4,293 |

- Returning customers: 2,708
- Non-returning (Y1 only): 1,531
- New (Y2 only): 1,585
- Retention: 2,708 / 4,239 = 63.9%

## Judgement calls (limitations)
- Cancellations are removed, not netted off against the original purchase.
- All exact duplicates are removed. 22,844 extra copies are dated 1-9 Dec 2010 (where the two sheets overlap) and 11,491 are dated elsewhere.
- Stock codes that do not start with five digits are treated as non-products. This includes postage, bank charges, adjustments, test entries and gift codes.