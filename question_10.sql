
WITH employee_category_sales AS (
    SELECT 
        c.category_name,
        CONCAT(e.first_name, ' ', e.last_name) AS full_name,
        SUM(od.unit_price * od.quantity * (1 - od.discount)) AS total_sales_including_discount
    FROM employees e
    JOIN orders o ON e.employee_id = o.employee_id
    JOIN order_details od ON o.order_id = od.order_id
    JOIN products p ON od.product_id = p.product_id
    JOIN categories c ON p.category_id = c.category_id
    GROUP BY c.category_name, e.employee_id, e.first_name, e.last_name
),
employee_total_sales AS (
    SELECT 
        CONCAT(e.first_name, ' ', e.last_name) AS full_name,
        SUM(od.unit_price * od.quantity * (1 - od.discount)) AS employee_total_sales
    FROM employees e
    JOIN orders o ON e.employee_id = o.employee_id
    JOIN order_details od ON o.order_id = od.order_id
    GROUP BY e.employee_id, e.first_name, e.last_name
),
all_employees_total_sales AS (
    SELECT 
        SUM(od.unit_price * od.quantity * (1 - od.discount)) AS grand_total_sales
    FROM employees e
    JOIN orders o ON e.employee_id = o.employee_id
    JOIN order_details od ON o.order_id = od.order_id
)
SELECT 
    ecs.category_name,
    ecs.full_name,
    ROUND(ecs.total_sales_including_discount::numeric, 2) AS total_sales_including_discount,
    ROUND((ecs.total_sales_including_discount / ets.employee_total_sales)::numeric, 5) AS percentage_of_employee_total,
    ROUND((ecs.total_sales_including_discount / aets.grand_total_sales)::numeric, 5) AS percentage_of_all_employees_total
FROM employee_category_sales ecs
JOIN employee_total_sales ets ON ecs.full_name = ets.full_name
CROSS JOIN all_employees_total_sales aets
ORDER BY ecs.category_name ASC, ecs.total_sales_including_discount DESC;
