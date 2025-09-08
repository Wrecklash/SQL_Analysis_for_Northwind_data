SELECT 
    c.category_name,
    CASE 
        WHEN p.unit_price < 20 THEN '1. Below $20'
        WHEN p.unit_price BETWEEN 20 AND 50 THEN '2. $20 - $50'
        WHEN p.unit_price > 50 THEN '3. Over $50'
    END AS price_range,
    COUNT(DISTINCT od.order_id) AS volume_of_orders,
    CAST(SUM(od.unit_price * od.quantity * (1 - od.discount)) AS INTEGER) AS total_amount_with_discount
FROM categories c
JOIN products p ON c.category_id = p.category_id
JOIN order_details od ON p.product_id = od.product_id
WHERE p.unit_price IS NOT NULL
GROUP BY c.category_name, 
    CASE 
        WHEN p.unit_price < 20 THEN '1. Below $20'
        WHEN p.unit_price BETWEEN 20 AND 50 THEN '2. $20 - $50'
        WHEN p.unit_price > 50 THEN '3. Over $50'
    END
ORDER BY c.category_name ASC, price_range ASC;
    