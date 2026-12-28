SELECT COUNT(*) AS raw_rows, MIN(InvoiceDate), MAX(InvoiceDate) FROM raw_transactions;

SELECT COUNT(*) AS rows_without_duplicates FROM (SELECT DISTINCT * FROM raw_transactions);

SELECT CASE WHEN InvoiceDate >= '2010-12-01' AND InvoiceDate < '2010-12-10' THEN 'sheet overlap' ELSE 'elsewhere' END AS part,
       SUM(n - 1) AS extra_copies
FROM (SELECT InvoiceDate, COUNT(*) AS n FROM raw_transactions
      GROUP BY Invoice, StockCode, Description, Quantity, InvoiceDate, Price, CustomerID, Country)
GROUP BY part;

SELECT StockCode, COUNT(*) AS n FROM raw_transactions
WHERE StockCode NOT GLOB '[0-9][0-9][0-9][0-9][0-9]*'
GROUP BY StockCode ORDER BY n DESC LIMIT 30;

SELECT CASE
  WHEN CustomerID IS NULL THEN '1 missing customer'
  WHEN Invoice LIKE 'C%' THEN '2 cancellation'
  WHEN Quantity <= 0 THEN '3 bad quantity'
  WHEN Price <= 0 THEN '4 bad price'
  WHEN StockCode NOT GLOB '[0-9][0-9][0-9][0-9][0-9]*' THEN '5 non-product'
  WHEN InvoiceDate >= '2011-12-01' THEN '6 after window'
  ELSE '7 kept' END AS rule, COUNT(*) AS n
FROM (SELECT DISTINCT * FROM raw_transactions)
GROUP BY rule ORDER BY rule;