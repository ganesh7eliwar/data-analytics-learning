import pandas as pd

# Pandas Date and Time Operations

# Learning objectives
# By the end of this lesson, you should be able to:
# - Convert date strings into Pandas datetime values.
# - Extract the year, month, and day from dates.
# - Filter rows using date conditions.
# - Apply these operations to business datasets such as sales, orders, and employee records.

# Concept 1: pd.to_datetime()
# Definition
# Simple: pd.to_datetime() converts date-like values, often stored as strings, into datetime values that Pandas can work with.
# Technical: It converts supported date representations into Pandas datetime objects, typically using the datetime64[ns] dtype for standard date-time data.
# Why is it important for a Data Analyst?
# Real-world datasets often contain dates stored as text. Converting them to datetime allows you to
# filter records by date and extract date components for reporting.

# Syntax
# pd.to_datetime(data)

# - data: a date string, Series, or other supported date-like input.
# - pd.to_datetime() returns the converted result; assign it back to a column to keep the conversion in your DataFrame.
# Example

sales = pd.DataFrame({
  "order_id": [101, 102, 103, 104],
  "order_date": ["2026-01-15", "2026-02-20", "2026-03-10", "2026-01-25"],
  "sales": [5000, 7000, 4500, 6000]
})

sales["order_date"] = pd.to_datetime(sales["order_date"])
print(sales.dtypes)
print(sales)

# Output, showing the relevant columns:
# order_id               int64
# order_date    datetime64[ns]
# sales                  int64
# dtype: object

# Explanation: Before conversion, order_date contains strings. After conversion,
# Pandas recognizes the column as datetime data, allowing proper date-based operations.

# Extract year, month, and day with .dt
# Once a column is in datetime format, use the .dt accessor to extract date components.

# Expression                      Returns
# sales["order_date"].dt.year     Year
# sales["order_date"].dt.month    Month number, 1–12
# sales["order_date"].dt.day      Day of the month, 1–31

# Example
# Using the sales DataFrame above:

sales["year"] = sales["order_date"].dt.year
sales["month"] = sales["order_date"].dt.month
sales["day"] = sales["order_date"].dt.day

print(sales[["order_date", "year", "month", "day"]])

# Output:
#   order_date    year  month   day
# 0 2026-01-15    2026      1    15
# 1 2026-02-20    2026      2    20
# 2 2026-03-10    2026      3    10
# 3 2026-01-25    2026      1    25

# Explanation: These new columns make it easier to analyze sales by year or month.
# Notice that .dt.month returns a number, not a month name.

# Interview point: The .dt accessor is used for datetime-like Series.
# If the column is still stored as strings, convert it first using pd.to_datetime().

# Filter rows by date
# Date filtering works much like filtering numeric columns: use comparison operators such as >, <, >=, and <=.

# Example A — Orders after a date
march_orders = sales[sales["order_date"] > "2026-01-31"]
print(march_orders[["order_id", "order_date", "sales"]])

# Output:
#   order_id    order_date    sales
# 1 102         2026-02-20     7000
# 2 103         2026-03-10     4500

# The variable is named march_orders, but the filter actually returns orders after January 31,
# including February and March. The name doesn't determine the filter; the condition does.

# Example B — Orders within a date range
jan_orders = sales[
  (sales["order_date"] >= "2026-01-01") & (sales["order_date"] <= "2026-01-31")
]
print(jan_orders[["order_id", "order_date", "sales"]])

# Output:
#   order_id  order_date    sales
# 0 101       2026-01-15     5000
# 3 104       2026-01-25     6000

# The parentheses around each condition are important when combining conditions with Pandas' & operator.

# Business applications
# - Find orders placed during a particular month.
# - Analyze monthly sales trends.
# - Identify employees hired after a specific date.
# - Filter customer transactions for a reporting period.

# Interview revision
# 1. Why use pd.to_datetime()?
# To convert supported date representations into datetime data for date-based operations.
# 2. What does .dt.month return?
# The month number, from 1 to 12.
# 3. How do you filter records within a date range?
# Combine a lower-bound and upper-bound condition using &, with each condition in parentheses.
# 4. What is a common mistake?
# Comparing date strings without first ensuring the data is represented consistently and correctly as dates.

# Hands-on practice

orders = pd.DataFrame({
    "order_id": [201, 202, 203, 204, 205],
    "order_date": [
        "2026-01-10",
        "2026-02-15",
        "2026-01-25",
        "2026-03-05",
        "2026-02-28"
    ],
    "sales": [4000, 6500, 5200, 8000, 7000]
})

# Q1. Write the code to convert orders["order_date"] to datetime and save the result in the DataFrame.

orders['order_date'] = pd.to_datetime(orders['order_date'])
print(f"Output: \n{orders}")

# Q2. Extract the year — 2 points
# Add a column named year containing the year from each order date.

orders['year'] = orders['order_date'].dt.year
print(f"Output: \n{orders}")

# Q3. Extract the month — 2 points
# Add a column named month containing the month number from each order date.

orders['month'] = orders['order_date'].dt.month
print(f"Output: \n{orders}")

# Q4. Filter January orders — 2 points
# Filter orders dated from January 1 through January 31, 2026, inclusive. Display order_id, order_date, and sales.

orders_jan = orders[
  orders["month"] == 1
]
print(f"Output: \n{orders_jan[['order_id', 'order_date', 'sales']]}")

# Expected Answer:
orders_jan = orders[
    (orders["order_date"] >= "2026-01-01") &
    (orders["order_date"] <= "2026-01-31")
]

print(orders_jan[["order_id", "order_date", "sales"]])


# Q5. Predict the output — 2 points
# After converting order_date to datetime, what month numbers will this expression return?

print(f"Output: \n{orders["order_date"].dt.month}")
