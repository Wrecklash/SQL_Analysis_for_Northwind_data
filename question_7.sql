WITH regional_suppliers AS (
    SELECT 
        s.supplier_id,
        s.country,
        CASE 
            WHEN s.country IN ('USA', 'Canada', 'Mexico', 'Brazil', 'Argentina') THEN 'America'
            WHEN s.country IN ('UK', 'Germany', 'France', 'Italy', 'Spain', 'Netherlands', 'Sweden', 'Norway', 'Denmark', 'Finland', 'Poland', 'Austria', 'Switzerland', 'Belgium', 'Portugal', 'Ireland') THEN 'Europe'
            WHEN s.country IN ('Japan', 'Singapore', 'Australia', 'China', 'India', 'Thailand', 'Malaysia', 'Philippines', 'South Korea', 'Taiwan', 'Hong Kong', 'New Zealand') THEN 'Asia-Pacific'
            ELSE 'Other'
        END AS supplier_region
    FROM suppliers s
)
SELECT 
    c.category_name,
    rs.supplier_region,
    SUM(p.unit_in_stock) AS total_units_in_stock,
    SUM(p.unit_on_order) AS total_units_on_order,
    SUM(p.reorder_level) AS total_reorder_level
FROM regional_suppliers rs
JOIN products p ON rs.supplier_id = p.supplier_id
JOIN categories c ON p.category_id = c.category_id
WHERE p.unit_in_stock IS NOT NULL
GROUP BY c.category_name, rs.supplier_region
ORDER BY c.category_name ASC, rs.supplier_region ASC, SUM(p.reorder_level) ASC;