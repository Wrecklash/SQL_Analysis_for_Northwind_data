
WITH category_stats AS (
    SELECT 
        c.category_id,
        c.category_name,
        AVG(p.unit_price) AS avg_unit_price,
        PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY p.unit_price) AS median_unit_price
    FROM categories c
    JOIN products p ON c.category_id = p.category_id
    WHERE p.unit_price IS NOT NULL
    GROUP BY c.category_id, c.category_name
)
SELECT 
    cs.category_name,
    p.product_name,
    p.unit_price,
    ROUND(cs.avg_unit_price::numeric, 2) AS category_avg_unit_price,
    ROUND(cs.median_unit_price::numeric, 2) AS category_median_unit_price,
    CASE 
        WHEN p.unit_price < cs.avg_unit_price THEN 'Below Average'
        WHEN p.unit_price > cs.avg_unit_price THEN 'Above Average'
        WHEN p.unit_price = cs.avg_unit_price THEN 'Equal to Average'
    END AS position_vs_avg,
    CASE 
        WHEN p.unit_price < cs.median_unit_price THEN 'Below Median'
        WHEN p.unit_price > cs.median_unit_price THEN 'Over Median'
        WHEN p.unit_price = cs.median_unit_price THEN 'Equal Median'
    END AS position_vs_median
FROM products p
JOIN category_stats cs ON p.category_id = cs.category_id
WHERE p.unit_price IS NOT NULL
    AND p.discontinued = 0
ORDER BY cs.category_name ASC, p.product_name ASC;
