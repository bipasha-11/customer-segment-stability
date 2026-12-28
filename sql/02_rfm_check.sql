SELECT CustomerID,
       CAST(julianday('2010-12-01') - julianday(date(MAX(InvoiceDate))) AS INTEGER) AS Recency,
       COUNT(DISTINCT Invoice) AS Frequency,
       ROUND(SUM(LineTotal), 2) AS Monetary
FROM clean_transactions
WHERE Period = 'Y1'
GROUP BY CustomerID
ORDER BY CustomerID
LIMIT 20;

SELECT CustomerID,
       CAST(julianday('2011-12-01') - julianday(date(MAX(InvoiceDate))) AS INTEGER) AS Recency,
       COUNT(DISTINCT Invoice) AS Frequency,
       ROUND(SUM(LineTotal), 2) AS Monetary
FROM clean_transactions
WHERE Period = 'Y2'
GROUP BY CustomerID
ORDER BY CustomerID
LIMIT 20;