import pandas as pd

# Read the CSV file
df = pd.read_csv("Data/Sample - Superstore.csv", encoding="latin1")

# Display first 5 rows
print(df.head())

# Display rows and columns
print(df.shape)

# Display column names
print(df.columns)

# Dataset information
print("\n--- Dataset Information ---")
print(df.info())

# Statistical summary
print("\n--- Statistical Summary ---")
print(df.describe())

# Missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())

# Duplicate records
print("\n--- Duplicate Records ---")
print(df.duplicated().sum())

df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

print("\n--- Data Types After Conversion ---")
print(df[['Order Date', 'Ship Date']].dtypes)

# calculate the shipping duration
df['Shipping Duration'] = (df['Ship Date'] - df['Order Date']).dt.days
print("\n--- Shipping Duration ---")
print(df[['Order Date', 'Ship Date', 'Shipping Duration']].head())  

# check missing values

print(df.isnull().sum())
print(df.duplicated().sum())

print(df.dtypes)


# 1. Check missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())

# 2. Check duplicate records
print("\n--- Duplicate Records ---")
print(df.duplicated().sum())

# 3. Check negative shipping duration
print("\n--- Negative Shipping Duration ---")
print(df[df["Shipping Duration"] < 0])

# 4. Check negative quantity
print("\n--- Negative Quantity ---")
print(df[df["Quantity"] < 0])
print(df.info())


# Extract year from Order Date
df["Order Year"] = df["Order Date"].dt.year

# Extract month number
df["Order Month"] = df["Order Date"].dt.month

# Extract month name
df["Month Name"] = df["Order Date"].dt.month_name()

# Extract day name
df["Day Name"] = df["Order Date"].dt.day_name()

# Display new columns
print("\n--- Feature Engineering ---")
print(df[[
    "Order Date",
    "Order Year",
    "Order Month",
    "Month Name",
    "Day Name",
    "Shipping Duration"
]].head())

print("\n--- Final Dataset ---")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])
print(df.columns.tolist())


# Basic Business Analysis

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()
total_orders = df["Order ID"].nunique()

print("\n--- Business Summary ---")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Quantity:", total_quantity)
print("Total Orders:", total_orders)


# Category-wise Analysis

category_analysis = df.groupby("Category").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Quantity": "sum"
})

print("\n--- Category-wise Analysis ---")
print(category_analysis.round(2))


# Region-wise Analysis

region_analysis = df.groupby("Region").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Quantity": "sum"
})

print("\n--- Region-wise Analysis ---")
print(region_analysis.round(2))

# Monthly Sales Analysis

monthly_sales = df.groupby(
    ["Order Year", "Order Month"]
).agg({
    "Sales": "sum",
    "Profit": "sum"
})

print("\n--- Monthly Sales Analysis ---")
print(monthly_sales.round(2))


import matplotlib.pyplot as plt

# Convert grouped data into a DataFrame
monthly_chart = monthly_sales.reset_index()

# Create year-month labels
monthly_chart["Period"] = (
    monthly_chart["Order Year"].astype(str)
    + "-"
    + monthly_chart["Order Month"].astype(str).str.zfill(2)
)

# Create line chart
plt.figure(figsize=(12, 5))

plt.plot(
    monthly_chart["Period"],
    monthly_chart["Sales"],
    marker="o",
    label="Monthly Sales"
)

plt.title("Monthly Sales Trend (2014–2017)")
plt.xlabel("Month")
plt.ylabel("Sales ($)")
plt.xticks(rotation=90)
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()

# Top 10 Products by Sales

top_products = df.groupby("Product Name")["Sales"].sum()

top_products = top_products.sort_values(
    ascending=False
).head(10)

print("\n--- Top 10 Products ---")
print(top_products.round(2))

# Top 10 Products Bar Chart

import matplotlib.pyplot as plt

plt.figure(figsize=(12, 7))

top_products.sort_values().plot(
    kind="barh"
)

plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales ($)")
plt.ylabel("Product Name")

plt.tight_layout()
plt.show()

# Top 10 Products by Profit

top_profit = df.groupby("Product Name")["Profit"].sum()

top_profit = top_profit.sort_values(
    ascending=False
).head(10)

print("\n--- Top 10 Products by Profit ---")
print(top_profit.round(2))

import matplotlib.pyplot as plt

plt.figure(figsize=(12, 7))

top_profit.sort_values().plot(kind="barh")

plt.title("Top 10 Products by Profit")
plt.xlabel("Total Profit ($)")
plt.ylabel("Product Name")

plt.tight_layout()
plt.show()

df.to_csv("Data/cleaned_superstore.csv", index=False)