# Beginner Friendly Sales Analysis

I built this project to practice data analysis using Python, Pandas, NumPy, and Matplotlib. I wanted to start with a small dataset so that beginners could focus on understanding the analysis instead of dealing with thousands of rows.

The dataset has 100 rows and 7 columns. The project takes you through the process of loading a CSV file, checking the data, answering sales-related questions, and visualizing the results.

## What questions does this project answer?

- Which category generates the most revenue?
- Which region performs best in terms of sales?
- Which product sells the most units?
- Which product generates the highest revenue?
- How do sales change from month to month?
- What is the average sales amount per order?
- What percentage of total revenue comes from each category?

## Tools and libraries

- **Python** – Used to write the analysis code.
- **Pandas** – Used to load, explore, clean, group, and filter the data.
- **NumPy** – Used to calculate totals, averages, and other statistics.
- **Matplotlib** – Used to visualize sales through charts.
- **Git and GitHub** – Used to track changes and share the project.

## About the dataset

The dataset is stored in `sales_dataset.csv` and contains 100 sales records across 7 columns.

- `Order_ID` – Unique ID for each order
- `Date` – Date of the sale
- `Category` – Product category
- `Product` – Name of the product
- `Region` – Region where the sale took place
- `Quantity` – Number of units sold
- `Sales_Amount` – Total sales amount for the order

## Project files

```text
Beginner_friendly_sales_Analysis/
├── main.py
├── sales_dataset.csv
├── requirements.txt
├── .gitignore
└── README.md
```

- `main.py` contains the analysis code.
- `sales_dataset.csv` contains the sales data.
- `requirements.txt` lists the Python packages needed to run the project.
- `.gitignore` tells Git which local files and folders to ignore.

## How the analysis works

### 1. Explore the dataset

The first step is to understand the data before performing any calculations. I check the number of rows and columns, column names, data types, and basic statistics using Pandas.

### 2. Check data quality

I check for missing values and duplicate rows. Duplicate rows are removed before the analysis. I also convert the `Date` column to datetime so that I can group sales by month.

### 3. Calculate basic statistics

Using NumPy, I calculate:

- Total and average sales
- Maximum and minimum sales
- Median sales
- Total and average quantity sold

### 4. Analyze sales by category and region

I use `groupby()` to calculate the total sales amount for each category and region. Bar charts make it easier to compare their performance.

### 5. Compare products by quantity and revenue

I analyze products in two different ways:

- By the total number of units sold
- By the total revenue generated

This is useful because the product that sells the most units may not generate the most revenue. A higher-priced product can generate more revenue even if fewer units are sold.

### 6. Explore monthly sales

I extract the month from the `Date` column and calculate total sales for each month. A line chart shows how sales change over time.

### 7. Filter and summarize orders

I use Boolean indexing and `query()` to find records that meet specific conditions, such as high-value orders or Electronics orders with more than five units.

I also use `agg()` to calculate multiple statistics for each category, including order count, total quantity, and minimum, maximum, and average sales.

### 8. Calculate revenue contribution

A pie chart shows how much each category contributes to the total sales revenue.

## Key findings

The analysis shows that:

- Electronics contributes approximately 86% of total sales revenue.
- North generates the most revenue among the regions.
- Central generates the least regional revenue.
- Backpack is the best-selling product by quantity, with 112 units sold.

## Charts included

- Category-wise sales — Bar chart
- Region-wise sales — Bar chart
- Product-wise quantity sold — Horizontal bar chart
- Top 5 products by revenue — Bar chart
- Monthly sales — Line chart
- Category revenue contribution — Pie chart

## How to run the project

Make sure Python is installed on your computer.

**Step 1:** Clone the repository.

```bash
git clone https://github.com/Elishaperumalla/Beginner_friendly_sales_Analysis.git
```

**Step 2:** Open the project folder.

```bash
cd Beginner_friendly_sales_Analysis
```

**Step 3:** Install the required libraries.

```bash
python -m pip install -r requirements.txt
```

**Step 4:** Run the analysis.

```bash
python main.py
```

The results will appear in the terminal, and the charts will open using Matplotlib.

## Who is this project for?

This project is for beginners who know a little Python and want to practice data analysis. It can also be useful for college students and anyone learning Pandas, NumPy, and Matplotlib.

If you're trying the project for the first time, I suggest running the code one section at a time. You can also change the filtering conditions or group the data differently to answer your own sales questions.

## Suggestions

If you find a mistake or have an idea for improving the analysis, feel free to open an issue or submit a pull request.
