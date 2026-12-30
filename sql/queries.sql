-- Query 01
SELECT * FROM sales_transactions LIMIT 10;

-- Query 02
SELECT InvoiceNo, Description, Quantity, Revenue FROM sales_transactions LIMIT 20;

-- Query 03
SELECT DISTINCT Country FROM sales_transactions;

-- Query 04
SELECT Country, Quantity, UnitPrice, Description, Revenue
FROM sales_transactions
WHERE Country = 'Germany'
LIMIT 20;

-- Query 05
SELECT Country, Quantity, UnitPrice
FROM sales_transactions
WHERE Country ='Germany' AND Quantity > 10 AND UnitPrice > 5;

-- Query 06
SELECT Quantity, UnitPrice, Country, Description, Revenue
FROM sales_transactions
ORDER BY Revenue DESC
LIMIT 10;

-- Query 07
SELECT COUNT(*) AS total_rows
FROM sales_transactions;

-- Query 08
SELECT ROUND(SUM(Revenue), 2) AS gross_revenue
FROM sales_transactions;

-- Query 09
SELECT COUNT(DISTINCT InvoiceNo)
FROM sales_transactions;

-- Query 10
SELECT COUNT(DISTINCT CustomerID)
FROM sales_transactions
WHERE CustomerID IS NOT NULL;

-- Query 11
SELECT StockCode, SUM(Quantity) AS most_sold
FROM sales_transactions
GROUP BY StockCode
ORDER BY most_sold DESC
LIMIT 5;

-- Query 12
SELECT Country, ROUND(SUM(Revenue), 2) AS total_revenue
FROM sales_transactions
GROUP BY Country
ORDER BY total_revenue DESC
LIMIT 5;

-- Query 13
SELECT CustomerID, ROUND(SUM(Revenue), 2) AS total_spending
FROM sales_transactions
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY total_spending DESC
LIMIT 5;

-- Query 14
SELECT strftime('%Y-%m', InvoiceDate) AS year_month, ROUND(SUM(Revenue), 2) AS top_month
FROM sales_transactions
WHERE InvoiceDate < '2011-12-01'
GROUP BY year_month
ORDER BY top_month DESC
LIMIT 5;

-- Query 15
SELECT SUM(Revenue) / COUNT(DISTINCT InvoiceNo) AS AvgAmtPerOrder
FROM sales_transactions;

-- Query 14 - Monthly Visualisation
SELECT strftime('%Y-%m', InvoiceDate) AS year_month, ROUND(SUM(Revenue), 2) AS top_month
FROM sales_transactions
WHERE InvoiceDate < '2011-12-01'
GROUP BY year_month
ORDER BY year_month ASC