-- Customer Shopping Behavior & Revenue Analytics
-- SQLite-compatible queries. Import data/orders.csv as a table named orders.

-- 1. Overall business KPIs
SELECT COUNT(*) AS total_orders,
       ROUND(SUM(revenue), 2) AS net_revenue,
       COUNT(DISTINCT customer_id) AS unique_customers,
       ROUND(100.0 * SUM(CASE WHEN returned = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS return_rate_pct,
       ROUND(SUM(revenue) / COUNT(*), 2) AS average_order_value
FROM orders;

-- 2. Revenue and order volume by category
SELECT category, COUNT(*) AS orders, ROUND(SUM(revenue), 2) AS net_revenue
FROM orders
GROUP BY category
ORDER BY net_revenue DESC;

-- 3. Monthly revenue trend
SELECT substr(order_date, 1, 7) AS sales_month,
       COUNT(*) AS orders,
       ROUND(SUM(revenue), 2) AS net_revenue
FROM orders
GROUP BY sales_month
ORDER BY sales_month;

-- 4. City performance
SELECT city, COUNT(*) AS orders, ROUND(SUM(revenue), 2) AS net_revenue
FROM orders
GROUP BY city
ORDER BY net_revenue DESC;

-- 5. Return rate by category
SELECT category,
       COUNT(*) AS total_orders,
       SUM(CASE WHEN returned = 1 THEN 1 ELSE 0 END) AS returned_orders,
       ROUND(100.0 * SUM(CASE WHEN returned = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS return_rate_pct
FROM orders
GROUP BY category
ORDER BY return_rate_pct DESC;

-- 6. Sales channel contribution
SELECT channel, COUNT(*) AS orders, ROUND(SUM(revenue), 2) AS net_revenue
FROM orders
GROUP BY channel
ORDER BY net_revenue DESC;

-- 7. Most popular payment method
SELECT payment_method, COUNT(*) AS transactions
FROM orders
GROUP BY payment_method
ORDER BY transactions DESC;
