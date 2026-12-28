DROP TABLE IF EXISTS clean_transactions;

CREATE TABLE clean_transactions AS
SELECT Invoice, StockCode, Description, Quantity, InvoiceDate, Price, CustomerID, Country,
       Quantity * Price AS LineTotal,
       CASE WHEN InvoiceDate >= '2009-12-01' AND InvoiceDate < '2010-12-01' THEN 'Y1'
            WHEN InvoiceDate >= '2010-12-01' AND InvoiceDate < '2011-12-01' THEN 'Y2' END AS Period
FROM (SELECT DISTINCT * FROM raw_transactions)
WHERE CustomerID IS NOT NULL
  AND Invoice NOT LIKE 'C%'
  AND Quantity > 0
  AND Price > 0
  AND StockCode GLOB '[0-9][0-9][0-9][0-9][0-9]*'
  AND InvoiceDate >= '2009-12-01' AND InvoiceDate < '2011-12-01';

SELECT Period, COUNT(*) AS rows_, COUNT(DISTINCT CustomerID) AS customers,
       MIN(InvoiceDate) AS first_date, MAX(InvoiceDate) AS last_date
FROM clean_transactions
GROUP BY Period;

SELECT COUNT(*) AS returning_customers FROM
  (SELECT DISTINCT CustomerID FROM clean_transactions WHERE Period = 'Y1') a
  JOIN (SELECT DISTINCT CustomerID FROM clean_transactions WHERE Period = 'Y2') b USING (CustomerID);