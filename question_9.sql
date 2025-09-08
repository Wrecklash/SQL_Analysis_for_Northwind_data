
SELECT 
    CONCAT(e.first_name, ' ', e.last_name) AS full_name,
    e.title AS job_title,
    ROUND(SUM(od.unit_price * od.quantity)::numeric, 2) AS total_sales_excluding_discount,
    COUNT(DISTINCT o.order_id) AS total_unique_orders,
    COUNT(o.order_id) AS total_orders,
    ROUND(AVG(od.unit_price * od.quantity)::numeric, 2) AS avg_product_amount_excluding_discount,
    ROUND((SUM(od.unit_price * od.quantity) / COUNT(DISTINCT o.order_id))::numeric, 2) AS avg_order_amount_excluding_discount,
    ROUND(SUM(od.unit_price * od.quantity * od.discount)::numeric, 2) AS total_discount_amount,
    ROUND(SUM(od.unit_price * od.quantity * (1 - od.discount))::numeric, 2) AS total_sales_including_discount,
    ROUND((SUM(od.unit_price * od.quantity * od.discount) / SUM(od.unit_price * od.quantity) * 100)::numeric, 2) AS total_discount_percentage
FROM employees e
JOIN orders o ON e.employee_id = o.employee_id
JOIN order_details od ON o.order_id = od.order_id
GROUP BY e.employee_id, e.first_name, e.last_name, e.title
ORDER BY SUM(od.unit_price * od.quantity * (1 - od.discount)) DESC;
