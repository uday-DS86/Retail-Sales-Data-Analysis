# Retail Sales Data Analysis

## Project Overview
This project analyzes retail sales data to identify business trends, product performance, customer behavior, and regional profitability. The goal is to generate actionable business insights using Python, PostgreSQL, and Power BI.

## Business Objectives
- Analyze overall sales and profit performance.
- Identify top-performing products.
- Understand sales trends over time.
- Analyze customer segments.
- Compare regional sales and profitability.
- Identify profitable and less-profitable product categories.

## Tools & Technologies
- **Python:** Data cleaning and exploratory data analysis.
- **Pandas & NumPy:** Data manipulation and analysis.
- **Matplotlib:** Data visualization.
- **PostgreSQL:** SQL queries and business analysis.
- **Power BI:** Interactive dashboard development.

## Dataset
- Dataset: Sample Superstore
- Total Records: 9,994
- Original Columns: 21
- Final Columns: 26

## Dataset Source

**Dataset:** Sample Superstore

**Original Source:** [Tableau Sample Superstore Dataset](https://community.tableau.com/s/question/0D54T00000CWeX8SAL/sample-superstore-sales-excelxls)

The dataset was obtained through Kaggle, which acknowledges Tableau as the original source. The dataset is not included in this repository.

To run this project, obtain the dataset from an authorized source and place it in the `Data/` folder.

## Project Workflow

### 1. Data Cleaning – Python
- Loaded the retail sales dataset.
- Checked missing values and duplicate records.
- Converted order and shipping dates into datetime format.
- Created shipping duration.
- Extracted order year, month, month name, and day name.
- Exported the cleaned dataset.

### 2. Exploratory Data Analysis – Python
- Analyzed total sales, profit, quantity, and orders.
- Performed category-wise and region-wise analysis.
- Identified top 10 products by sales and profit.
- Analyzed monthly sales and profit trends.

### 3. SQL Analysis – PostgreSQL
- Overall business performance.
- Category-wise sales and profit.
- Top 10 products by sales and profit.
- Region-wise performance.
- Monthly sales and profit trends.
- Profit margin calculation.

### 4. Power BI Dashboard
Created three interactive report pages:

**Page 1 – Sales Performance Dashboard**
- Total Sales
- Total Profit
- Total Orders
- Profit Margin
- Monthly Sales Trend
- Category-wise Sales
- Region-wise Sales
- Top 10 Products

**Page 2 – Product Analysis**
- Top 10 Products by Sales
- Top 10 Products by Profit
- Sales Performance by Sub-Category
- Profit Performance by Sub-Category

**Page 3 – Customer Analysis**
- Top 10 Customers by Sales
- Sales Performance by Customer Segment
- Profit Performance by Region
- Interactive Region, Segment, and Year slicers

## Key Business Metrics

| Metric | Value |
|---|---:|
| Total Sales | $2,297,201.07 |
| Total Profit | $286,397.79 |
| Total Orders | 5,009 |
| Total Quantity | 37,873 |
| Profit Margin | 12.47% |

## Key Insights
- Technology generated the highest overall sales and profit among the three categories.
- The West region generated the highest regional sales and profit.
- The Canon imageCLASS 2200 Advanced Copier was the top product by both sales and profit.
- November 2017 recorded the highest monthly sales.
- The overall profit margin was approximately 12.47%.

## Project Structure
```text
## Project Structure

Retail_Sales_Analysis/
│
├── Data/
│   ├── Sample - Superstore.csv
│   └── cleaned_superstore.csv
│
├── notebooks/
│   └── day1_analysis.py
│
├── powerbi/
│   └── retail.pbix
│
├── sql/
│   └── retail_sales_analysis.sql
│
├── dashboard_screenshots/
│   ├── 01_Sales_Dashboard.png
│   ├── 02_Product_Analysis.png
│   └── 03_Customer_Analysis.png
│
└── README.md
```

## Conclusion
This project demonstrates practical skills in data cleaning, exploratory data analysis, SQL querying, business intelligence, and interactive dashboard development using a retail sales dataset.


## Power BI Dashboard Screenshots

### 1. Sales Performance Dashboard
![Sales Dashboard](dashboard_screenshots/01_Sales_Dashboard.png)

### 2. Product Analysis Dashboard
![Product Analysis](dashboard_screenshots/02_Product_Analysis.png)

### 3. Customer Analysis Dashboard
![Customer Analysis](dashboard_screenshots/03_Customer_Analysis.png)
