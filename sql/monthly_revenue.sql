SELECT strftime('%Y-%m', InvoiceDate) AS year_month, ROUND(SUM(Revenue), 2) AS top_month
FROM sales_transactions
WHERE InvoiceDate < '2011-12-01'
GROUP BY year_month
ORDER BY year_month ASC