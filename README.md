# Northwind Database Analysis

A comprehensive SQL analysis project for the Northwind Traders database, featuring business intelligence queries, interactive visualizations, and detailed performance insights.

## 📊 Project Overview

This project analyzes the Northwind Traders database to provide business insights across multiple departments including Product Management, Logistics, HR, Pricing, and Sales. The analysis includes 10 key business questions with SQL queries, interactive HTML reports, and data visualizations.

## 🚀 Features

- **10 Business Analysis Queries**: Comprehensive SQL queries covering different business aspects
- **Interactive HTML Report**: Professional report with embedded charts and visualizations
- **Data Visualization**: Automated chart generation using Python and matplotlib
- **Database Setup**: Complete PostgreSQL setup instructions
- **Real-time Results**: CSV export functionality for all query results

## 📁 Project Structure

```
├── SQL Queries/
│   ├── question_1.sql          # Product pricing analysis ($20-$50 range)
│   ├── question_2.sql          # Shipping performance by country
│   ├── question_3.sql          # Employee demographics and structure
│   ├── question_4.sql          # Monthly performance trends
│   ├── question_5.sql          # Price increase analysis
│   ├── question_6.sql          # Category performance by price range
│   ├── question_7.sql          # Regional supplier stock analysis
│   ├── question_8.sql          # Product vs category pricing
│   ├── question_9.sql          # Employee performance KPIs
│   └── question_10.sql         # Employee specialization analysis
├── Reports/
│   ├── 94692_DSP_AT1_Interactive_Report.html  # Main interactive report
│   └── 94692_DSP_AT1_Final_Report.txt         # Text version report
├── Database/
│   └── northwind.postgre.sql   # Complete database schema and data
├── Scripts/
│   └── create_all_charts.py    # Chart generation script
└── Documentation/
    ├── SETUP_INSTRUCTIONS.md   # Database setup guide
    └── requirements.txt        # Python dependencies
```

## 🛠️ Setup Instructions

### Prerequisites
- PostgreSQL 12+ installed and running
- Python 3.7+ with pip
- Modern web browser

### Database Setup
1. Create the Northwind database:
   ```sql
   CREATE DATABASE northwind;
   ```

2. Load the database schema and data:
   ```bash
   psql -U postgres -d northwind -f northwind.postgre.sql
   ```

### Python Environment
1. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

2. Generate charts (optional):
   ```bash
   python create_all_charts.py
   ```

## 📈 Business Questions Analyzed

1. **Product Team**: Which products are priced between $20 and $50?
2. **Logistics Team**: Which countries had shipping performance issues in 1998?
3. **HR Team**: What is the employee structure and demographics?
4. **Logistics Team**: What are the monthly performance trends (1997-1998)?
5. **Pricing Team**: Which products have price increases outside 20%-30% range?
6. **Pricing Team**: How do categories perform across different price ranges?
7. **Logistics Team**: What is the regional supplier stock distribution?
8. **Pricing Team**: How do products compare to their category averages?
9. **Sales Team**: What are the employee performance KPIs?
10. **Sales Team**: How specialized are employees across product categories?

## 📊 Key Insights

- **Product Analysis**: 27 products identified in the $20-$50 price range
- **Shipping Performance**: 8 countries with performance issues in 1998
- **Employee Structure**: 10 employees across 4 different roles
- **Performance Trends**: Monthly order volume analysis across 1997-1998
- **Pricing Strategy**: Products with anomalous price increases identified
- **Category Performance**: Revenue analysis across price segments
- **Supply Chain**: Regional inventory distribution insights
- **Competitive Positioning**: Product pricing vs category benchmarks
- **Sales Performance**: Individual employee KPI analysis
- **Specialization**: Employee expertise across product categories

## 🎯 Usage

### Viewing the Report
1. Open `94692_DSP_AT1_Interactive_Report.html` in your web browser
2. Navigate through sections using the table of contents
3. View embedded charts and visualizations
4. Download CSV files for detailed data analysis

### Running Individual Queries
```bash
psql -U postgres -d northwind -f question_1.sql
```

### Generating Charts
```bash
python create_all_charts.py
```

## 📋 Requirements

- **Database**: PostgreSQL 12+
- **Python**: 3.7+
- **Dependencies**: 
  - pandas==2.1.4
  - psycopg2-binary==2.9.9
  - matplotlib (for chart generation)

## 🎓 Academic Context

This project was developed as part of the Master of Data Science and Innovation program at the University of Technology Sydney (UTS), specifically for the Data Science Practice course (94692).

## 📝 License

This project is for educational purposes as part of academic coursework.

## 🤝 Contributing

This is an academic project, but suggestions and improvements are welcome through issues or pull requests.

## 📞 Contact

For questions about this analysis or the underlying methodology, please refer to the detailed documentation in the project files.

---

**Note**: This analysis provides business intelligence insights for the Northwind Traders company based on historical data patterns and performance metrics.
