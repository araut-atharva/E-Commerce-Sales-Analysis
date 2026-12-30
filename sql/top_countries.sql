SELECT Country, ROUND(SUM(Revenue), 2) AS total_revenue
FROM sales_transactions
GROUP BY Country
ORDER BY total_revenue DESC
LIMIT 5;