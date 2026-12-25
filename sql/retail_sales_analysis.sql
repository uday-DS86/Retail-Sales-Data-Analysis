
-- ==========================================
-- RETAIL SALES DATA ANALYSIS
-- Tool: PostgreSQL
-- Dataset: Sample Superstore
-- Total Records: 9,994
-- ==========================================


-- 1. OVERALL BUSINESS PERFORMANCE

SELECT
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    SUM(quantity) AS total_quantity,
    COUNT(DISTINCT order_id) AS total_orders
FROM retail_sales;


-- 2. CATEGORY-WISE ANALYSIS

SELECT
    category,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    SUM(quantity) AS total_quantity
FROM retail_sales
GROUP BY category
ORDER BY total_sales DESC;


-- 3. TOP 10 PRODUCTS BY SALES

SELECT
    product_name,
    SUM(sales) AS total_sales
FROM retail_sales
GROUP BY product_name
ORDER BY total_sales DESC
LIMIT 10;


-- 4. TOP 10 PRODUCTS BY PROFIT

SELECT
    product_name,
    SUM(profit) AS total_profit
FROM retail_sales
GROUP BY product_name
ORDER BY total_profit DESC
LIMIT 10;


-- 5. REGION-WISE ANALYSIS

SELECT
    region,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    SUM(quantity) AS total_quantity
FROM retail_sales
GROUP BY region
ORDER BY total_sales DESC;


-- 6. MONTHLY SALES AND PROFIT ANALYSIS

SELECT
    order_year,
    order_month,
    month_name,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM retail_sales
GROUP BY order_year, order_month, month_name
ORDER BY order_year, order_month;


-- 7. HIGHEST SALES MONTH

SELECT
    order_year,
    month_name,
    SUM(sales) AS total_sales
FROM retail_sales
GROUP BY order_year, order_month, month_name
ORDER BY total_sales DESC
LIMIT 1;


-- 8. LOWEST SALES MONTH

SELECT
    order_year,
    month_name,
    SUM(sales) AS total_sales
FROM retail_sales
GROUP BY order_year, order_month, month_name
ORDER BY total_sales ASC
LIMIT 1;


-- 9. OVERALL PROFIT MARGIN

SELECT
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    ROUND(
        (SUM(profit) / SUM(sales)) * 100,
        2
    ) AS profit_margin_percentage
FROM retail_sales;
