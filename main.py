

# The main objective is to understand:
# - Which category generates the most sales?
# - Which region performs best?
# - Which product sells the most units?
# - Which product generates the highest revenue?
# - How do sales change month by month?
# - What is the average sales amount?


# 1. Import the required libraries
import pandas as pd
import numpy as np

import matplotlib.pyplot as plt


# 2. Load the dataset
df = pd.read_csv("sales_dataset.csv")


# 3. Explore the dataset
# Total rows and columns
print(df.shape)
# Column names
print(df.columns)
# Data types
print(df.dtypes)
# Dataset information
df.info()
# Statistical summary
print(df.describe())

# 4. Check missing values and duplicates
# Missing values in each column
print(df.isnull().sum())
# Total duplicate rows
print(df.duplicated().sum())
# Remove duplicate rows if necessary
df = df.drop_duplicates()

# 5. Basic analysis using NumPy

sales = df["Sales_Amount"].to_numpy()
quantity = df["Quantity"].to_numpy()

print("Total Sales:", np.sum(sales))
print("Average Sales:", np.mean(sales))
print("Maximum Sales:", np.max(sales))
print("Minimum Sales:", np.min(sales))
print("Median Sales:", np.median(sales))

print("Total Quantity:", np.sum(quantity))
print("Average Quantity:", np.mean(quantity))


# 6. Category-wise sales analysis
# Use groupby() to calculate total sales for each category.

category_sales = df.groupby("Category")["Sales_Amount"].sum()

print(category_sales)

# Visualize using a bar chart
category_sales.plot(kind="bar", color="skyblue")

plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Observation: Electronics generates the highest revenue, contributing approximately 86% of total sales.

# 7. Region-wise sales analysis

region_sales = df.groupby("Region")["Sales_Amount"].sum()

print(region_sales)

region_sales.plot(kind="bar", color="orange")

plt.title("Region-wise Sales")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Observation: North is the best-performing region, while Central generates the lowest revenue.

# 8. Product-wise quantity analysis
# Find which products sell the most units.

product_quantity = df.groupby("Product")["Quantity"].sum()

product_quantity = product_quantity.sort_values(
    ascending=False
)

print(product_quantity)

product_quantity.plot(kind="barh", color="seagreen")

plt.title("Product-wise Quantity Sold")
plt.xlabel("Quantity")
plt.ylabel("Product")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

# Observation: Backpack is the best-selling product by quantity, with 112 units sold.

# 9. Product-wise revenue analysis
product_sales = df.groupby("Product")["Sales_Amount"].sum()

product_sales = product_sales.sort_values(
    ascending=False
)

print(product_sales)

# Top 5 products by revenue
product_sales.head(5).plot(
    kind="bar",
    color="purple"
)

plt.title("Top 5 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Sales Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Here, you are comparing revenue rather than quantity. A product can sell fewer units but generate more revenue because of its higher price.

# 10. Monthly sales analysis
# First, convert the Date column into a datetime format.

df["Date"] = pd.to_datetime(df["Date"])

df["Month"] = df["Date"].dt.month

monthly_sales = df.groupby("Month")["Sales_Amount"].sum()

print(monthly_sales)

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales Amount")
plt.xticks(range(1, 13))
plt.grid(True)
plt.tight_layout()
plt.show()

# 11. Using agg() with multiple calculations
# Since your dataset contains both string and numeric columns, specify which columns should receive each aggregation function.

result = df.groupby("Category").agg({
    "Order_ID": "count",
    "Quantity": "sum",
    "Sales_Amount": ["sum", "mean", "max", "min"]
})

print(result)

# 12. Filtering data using Pandas
# High-value orders
high_sales = df[df["Sales_Amount"] > 100000]

print(high_sales)


# Electronics orders
electronics = df[df["Category"] == "Electronics"]

print(electronics)

# Multiple conditions
result = df[
    (df["Region"] == "North") &
    (df["Sales_Amount"] > 50000)
]

print(result)

# Using query()
result = df.query(
    "Category == 'Electronics' and Quantity > 5"
)

print(result)

# 13. Category-wise sales percentage
# Use a pie chart to understand each category's contribution to total revenue.

category_sales = df.groupby("Category")["Sales_Amount"].sum()

plt.pie(
    category_sales,
    labels=category_sales.index,
    autopct="%1.1f%%"
)

plt.title("Category Sales Contribution")
plt.axis("equal")
plt.show()

# 15. Final business insights
# Analysis	                        Result
# Total orders	                    100
# Total revenue                   	7,415,794.95
# Total units sold	                644
# Best category	                    Electronics
# Best region                     	North
# Lowest-performing region	        Central
# Best-selling product by quantity	Backpack
# Highest-value order             	Laptop
# Highest order value	            643,369.65