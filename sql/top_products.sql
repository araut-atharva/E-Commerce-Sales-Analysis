SELECT StockCode, SUM(Quantity) AS most_sold
FROM sales_transactions
GROUP BY StockCode
ORDER BY most_sold DESC
LIMIT 5;