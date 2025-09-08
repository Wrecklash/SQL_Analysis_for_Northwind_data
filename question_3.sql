SELECT 
    CONCAT(e.first_name, ' ', e.last_name) AS full_name,
    e.title AS job_title,
    EXTRACT(YEAR FROM AGE(e.hire_date, e.birth_date)) AS age_when_hired,
    CONCAT(m.first_name, ' ', m.last_name) AS reports_to
FROM employees e
LEFT JOIN employees m ON e.reports_to = m.employee_id
ORDER BY age_when_hired ASC, full_name ASC;