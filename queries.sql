-- Query 1: Overall KPIs
SELECT COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(revenue), 2) AS revenue,
       ROUND(SUM(profit), 2) AS profit,
       ROUND(100.0 * SUM(profit) / NULLIF(SUM(revenue), 0), 2) AS margin_pct
FROM sales;

-- Query 2: Monthly performance
SELECT SUBSTR(date, 1, 7) AS month,
       ROUND(SUM(revenue), 2) AS revenue,
       ROUND(SUM(profit), 2) AS profit
FROM sales GROUP BY month ORDER BY month;

-- Query 3: Category performance
SELECT category, ROUND(SUM(revenue), 2) AS revenue,
       ROUND(SUM(profit), 2) AS profit,
       ROUND(100.0 * SUM(profit) / NULLIF(SUM(revenue), 0), 2) AS margin_pct
FROM sales GROUP BY category ORDER BY revenue DESC;

-- Query 4: Geographic performance
SELECT region, COUNT(*) AS orders,
       ROUND(SUM(revenue), 2) AS revenue,
       ROUND(SUM(profit), 2) AS profit
FROM sales GROUP BY region ORDER BY revenue DESC;

-- Query 5: Product profitability
SELECT product, SUM(quantity) AS units,
       ROUND(SUM(profit), 2) AS profit
FROM sales GROUP BY product ORDER BY profit DESC;

-- Query 6: Customer repeat purchases
SELECT COUNT(*) AS customers,
       SUM(CASE WHEN orders > 1 THEN 1 ELSE 0 END) AS repeat_customers
FROM (SELECT customer_id, COUNT(*) AS orders FROM sales GROUP BY customer_id);

-- Query 7: Discount impact (descriptive, not causal)
SELECT discount, COUNT(*) AS orders,
       ROUND(100.0 * SUM(profit) / NULLIF(SUM(revenue), 0), 2) AS margin_pct
FROM sales GROUP BY discount ORDER BY discount;
