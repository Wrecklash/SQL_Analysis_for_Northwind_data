# Northwind Database Setup & Query Execution Guide

## 🎯 Purpose
This guide will help you set up the Northwind database and execute the SQL queries to generate real CSV results instead of using sample data.

## 📋 Prerequisites
- PostgreSQL installed and running
- Python 3.7+ installed
- Access to the `northwind.postgre.sql` file

## 🚀 Step-by-Step Setup

### 1. Database Setup
```sql
-- Connect to PostgreSQL as superuser
psql -U postgres

-- Create the database
CREATE DATABASE northwind;

-- Connect to the new database
\c northwind

-- Load the schema and data
\i northwind.postgre.sql

-- Verify tables were created
\dt
```

### 2. Python Environment Setup
```bash
# Install required Python packages
pip install -r requirements.txt
```

### 3. Configure Database Connection
Edit `generate_real_results.py` and update the `DB_CONFIG` section:
```python
DB_CONFIG = {
    'host': 'localhost',
    'database': 'northwind',
    'user': 'your_username',      # Change this
    'password': 'your_password',  # Change this
    'port': 5432
}
```

### 4. Execute Queries
**Option A: Using the batch file (Windows)**
```bash
run_queries.bat
```

**Option B: Using Python directly**
```bash
python generate_real_results.py
```

## 📊 Expected Results

After successful execution, you should see:
- ✅ Real CSV files with actual query results
- ✅ Proper filtering based on WHERE clauses and HAVING conditions
- ✅ Accurate data that matches the SQL query logic

## 🔍 What This Will Fix

### Before (Sample Data Issues):
- Question 1: CSV showed products outside $20-$50 range
- Question 2: CSV showed countries with <10 orders (should be >10)
- Question 4: CSV showed months with <35 orders (should be >35)
- Question 5: CSV showed products within 20-30% range (should be outside)

### After (Real Query Results):
- Question 1: Only products with unit_price BETWEEN 20 AND 50
- Question 2: Only countries with >10 orders and avg_days >= 5
- Question 4: Only months with >35 orders
- Question 5: Only products with price increases NOT BETWEEN 20-30%

## 🛠️ Troubleshooting

### Common Issues:

1. **Database Connection Error**
   - Check if PostgreSQL is running
   - Verify database name and credentials
   - Ensure `northwind.postgre.sql` was loaded successfully

2. **Query Execution Error**
   - Check if all required tables exist: `\dt`
   - Verify data was loaded: `SELECT COUNT(*) FROM products;`
   - Check for syntax errors in SQL files

3. **Empty Results**
   - Some queries may legitimately return no results
   - Check the HAVING clauses and WHERE conditions
   - Verify the data meets the filtering criteria

## 📁 Files Generated
After successful execution, these files will contain real data:
- `question1_results.csv` - Products in $20-$50 range
- `question2_results.csv` - Countries with shipping performance issues
- `question3_results.csv` - Employee information
- `question4_results.csv` - Monthly performance trends
- `question5_results.csv` - Products with price increase anomalies
- `question6_results.csv` - Category performance by price range
- `question7_results.csv` - Regional supplier stock analysis
- `question8_results.csv` - Product vs category pricing
- `question9_results.csv` - Employee performance KPIs
- `question10_results.csv` - Employee specialization analysis

## 🔄 Next Steps
1. Run the script to generate real CSV files
2. Refresh your HTML report
3. Update the report analysis to reflect actual results
4. Remove the "sample data" warnings from the report
