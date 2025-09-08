WITH first_prices AS (
    SELECT 
        od.product_id,
        od.unit_price AS first_unit_price
    FROM order_details od
    JOIN orders o ON od.order_id = o.order_id
    WHERE o.order_date = (
        SELECT MIN(o2.order_date)
        FROM orders o2
        JOIN order_details od2 ON o2.order_id = od2.order_id
        WHERE od2.product_id = od.product_id
    )
),
price_changes AS (
    SELECT 
        p.product_name,
        p.unit_price AS current_unit_price,
        fp.first_unit_price AS initial_unit_price,
        ((p.unit_price - fp.first_unit_price) / fp.first_unit_price * 100) AS percentage_increase
    FROM products p
    JOIN first_prices fp ON p.product_id = fp.product_id
    WHERE p.unit_price IS NOT NULL
        AND fp.first_unit_price IS NOT NULL
        AND fp.first_unit_price > 0
)
SELECT 
    product_name,
    ROUND(current_unit_price::numeric, 2) AS current_unit_price,
    ROUND(initial_unit_price::numeric, 2) AS initial_unit_price,
    ROUND(percentage_increase::numeric, 2) AS percentage_increase
FROM price_changes
WHERE percentage_increase > 0
    AND percentage_increase NOT BETWEEN 20 AND 30
ORDER BY percentage_increase ASC;
