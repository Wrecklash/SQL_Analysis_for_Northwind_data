-- =====================================================
-- NORTHWIND DATABASE ANALYSIS - ALL BUSINESS QUESTIONS
-- =====================================================
-- Assignment: Analysing Company Performance with SQL
-- 
-- This file contains all 10 SQL queries for the business questions
-- Each query is saved in separate files: question_1.sql through question_10.sql
--
-- =====================================================

-- QUESTION 1: Product Team - Products priced $20-$50
-- File: question_1.sql
-- Purpose: List products with unit price between $20 and $50
-- Output: product_name, unit_price (ordered by price descending)

-- QUESTION 2: Logistics Team - Countries performance in 1998
-- File: question_2.sql
-- Purpose: Countries with average days between order and shipping, total unique orders
-- Output: country, avg_days_between_order_shipping, total_unique_orders (ordered by country)

-- QUESTION 3: HR Team - Employee information
-- File: question_3.sql
-- Purpose: Employee details with age when hired and reporting structure
-- Output: full_name, job_title, age_when_hired, reports_to (ordered by age and name)

-- QUESTION 4: Logistics Team - Global performance 1997-1998
-- File: question_4.sql
-- Purpose: Monthly performance analysis for 1997-1998
-- Output: year_month, total_orders, total_freight (ordered by freight descending)

-- QUESTION 5: Pricing Team - Products with price increases not between 20%-30%
-- File: question_5.sql
-- Purpose: Products with unit price increases outside 20%-30% range
-- Output: product_name, current_unit_price, initial_unit_price, percentage_increase
-- Note: This query makes assumptions about initial pricing as historical data may not be available

-- QUESTION 6: Pricing Team - Category performance by price range
-- File: question_6.sql
-- Purpose: Category performance analysis by price ranges
-- Output: category_name, price_range, total_amount_with_discount (ordered by category and range)

-- QUESTION 7: Logistics Team - Regional supplier stocks by category
-- File: question_7.sql
-- Purpose: Current state of regional suppliers' stocks by category
-- Output: supplier_region, category_name, total_units_in_stock (ordered by category, region, reorder level)

-- QUESTION 8: Pricing Team - Product pricing vs category averages
-- File: question_8.sql
-- Purpose: Product pricing comparison against category averages and medians
-- Output: category_name, product_name, unit_price, category_avg_unit_price, category_median_unit_price, position_vs_avg

-- QUESTION 9: Sales Team - Employee performance KPIs
-- File: question_9.sql
-- Purpose: Comprehensive employee performance metrics
-- Output: full_name, job_title, total_sales_excluding_discount, total_unique_orders, total_orders, avg_product_amount_excluding_discount, avg_order_amount_excluding_discount, total_discount_amount

-- QUESTION 10: Sales Team - Employee performance by category
-- File: question_10.sql
-- Purpose: Employee performance analysis across categories with percentage breakdowns
-- Output: category_name, full_name, total_sales_including_discount, percentage_of_employee_total, percentage_of_all_employees_total

-- =====================================================
-- IMPORTANT NOTES:
-- =====================================================
-- 1. All queries are written for PostgreSQL
-- 2. Question 5 makes assumptions about initial pricing - you may need to adjust based on actual data
-- 3. Question 7 uses country-based regional classification - verify this matches your business requirements
-- 4. All queries include proper formatting as specified in the requirements
-- 5. Test each query with your actual Northwind database before submission
-- =====================================================
