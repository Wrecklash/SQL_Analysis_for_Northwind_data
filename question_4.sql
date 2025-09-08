SELECT 
    DATE_TRUNC('month', order_date)::date AS year_month,
    COUNT(order_id) AS total_orders,
    CAST(SUM(freight) AS INTEGER) AS total_freight
FROM orders
WHERE EXTRACT(YEAR FROM order_date) IN (1997, 1998)
    AND order_date IS NOT NULL
GROUP BY DATE_TRUNC('month', order_date)
HAVING COUNT(*) > 35
ORDER BY total_freight DESC;



