SELECT CustomerID, ROUND(SUM(Revenue), 2) AS total_spending
FROM sales_transactions
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY total_spending DESC
LIMIT 5;