SELECT 
    c.country,
    ROUND(AVG((o.shipped_date - o.order_date))::numeric, 2) AS avg_days_between_order_shipping,
    COUNT(DISTINCT o.order_id) AS total_unique_orders
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
WHERE EXTRACT(YEAR FROM o.order_date) = 1998
    AND o.shipped_date IS NOT NULL
    AND o.order_date IS NOT NULL
GROUP BY c.country
HAVING AVG((o.shipped_date - o.order_date)) >= 5
    AND COUNT(DISTINCT o.order_id) > 10
ORDER BY c.country ASC;
