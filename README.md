# PROJECT ATLAS
## Retail Performance & Profitability Intelligence

**Project Status:** Completed  
**Version:** 1.0  
**Category:** Business Intelligence | Data Analytics | Commercial Intelligence  
**Primary Tool:** Microsoft Power BI

---

## 1. Executive Overview

PROJECT ATLAS is an end-to-end retail business intelligence solution developed to transform large-scale transactional data into actionable commercial insights.

The platform analyses sales performance, profitability, product contribution, regional performance, customer behaviour and sales channel effectiveness. It provides decision-makers with a consolidated view of business performance through an interactive five-page Power BI reporting environment.

The project demonstrates how structured data modelling, analytical measures and business intelligence reporting can support strategic decision-making.

## 2. Business Objectives

- Evaluate overall revenue and profitability performance.
- Identify high-performing and underperforming products.
- Analyse regional sales contribution and profitability.
- Understand customer purchasing behaviour and value.
- Assess sales channel performance.
- Investigate discount patterns and their relationship with profitability.
- Support evidence-based commercial strategy.

## 3. Analytical Environment

PROJECT ATLAS consists of five interconnected reporting environments:

| Report Page | Analytical Focus |
|---|---|
| Executive Command Center | Overall business performance |
| Product & Margin Intelligence | Product contribution and profitability |
| Regional Intelligence | Geographic performance |
| Customer Intelligence | Customer value and purchasing activity |
| Commercial Strategy & Insights | Channel performance and commercial trends |

## 4. Data Architecture

The analytical model follows a dimensional data modelling approach, with a central sales fact table connected to five dimension tables.

**Fact Table**
- FactSales

**Dimension Tables**
- DimProduct
- DimCustomer
- DimDate
- DimRegion
- DimChannel

The dataset contains 60,000 sales transactions, 200 products, 5,000 customers, 1,065 dates, 10 regions and 4 sales channels.

## 5. Key Performance Indicators

The analytical model incorporates 15 DAX measures, including:

- Total Revenue
- Total Profit
- Total Orders
- Total Units Sold
- Profit Margin
- Average Order Value
- Total Discount
- Average Selling Price
- Total Cost
- Revenue Year-over-Year Growth
- Profit Year-over-Year Growth
- Monthly Revenue Growth

## 6. Dashboard Gallery

### Executive Command Center
![Executive Command Center](screenshots/01_Executive_Command_Center.png)

### Product & Margin Intelligence
![Product & Margin Intelligence](screenshots/02_Product_Margin_Intelligence.png)

### Regional Intelligence
![Regional Intelligence](screenshots/03_Regional_Intelligence.png)

### Customer Intelligence
![Customer Intelligence](screenshots/04_Customer_Intelligence.png)

### Commercial Strategy & Insights
![Commercial Strategy & Insights](screenshots/05_Commercial_Strategy_Insights.png)

## 7. Technology Stack

- Microsoft Power BI Desktop
- DAX
- Power Query
- Python
- CSV
- Dimensional Data Modelling

## 8. Data Quality & Validation

A dedicated Python-based data quality audit was implemented to validate the generated datasets before analytical reporting.

**Validation Result: 31/31 checks passed.**

The audit report is available in `docs/data_quality_audit.txt`.

## 9. Project Deliverables

- Interactive five-page Power BI report.
- Structured relational analytical dataset.
- Fifteen DAX measures.
- Five executive reporting environments.
- Python data generation script.
- Data quality audit documentation.
- Dashboard screenshots.

## 10. Business Value

PROJECT ATLAS demonstrates how transactional retail data can be transformed into a structured business intelligence environment that supports performance monitoring, profitability analysis, customer evaluation and commercial decision-making.

---

**PROJECT ATLAS | Turning Retail Data Into Commercial Intelligence.**