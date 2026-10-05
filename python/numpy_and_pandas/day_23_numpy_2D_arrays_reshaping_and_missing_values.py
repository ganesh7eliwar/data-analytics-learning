import numpy as np

# NumPy 2D Arrays, Axis, Reshaping & Missing Values

# What is a 2D NumPy array?
# So far, you've worked mainly with a 1D array:

sales = np.array([100, 200, 300, 400])
print(f'1D array shape: {sales.shape}')

# Think of it as:
# [100, 200, 300, 400]

# A 2D array has rows and columns:

sales = np.array([
  [100, 200, 300],
  [150, 250, 350],
  [120, 220, 320]
])

# Visualize it as a table:
#           Jan   Feb   Mar
# Employee1 100   200   300
# Employee2 150   250   350
# Employee3 120   220   320

# So:
# - 3 rows
# - 3 columns

print(f'2D array shape: {sales.shape}')

# Output:
# (3, 3)

# The first number is rows.
# The second number is columns.

# Indexing a 2D array

# The general syntax is:
# array[row, column]

# Example:

sales = np.array([
  [100, 200, 300],
  [150, 250, 350],
  [120, 220, 320]
])

# Get the first row:
print(f'First Row: {sales[0]}')

# Output:
# [100 200 300]

# Get the second row:
print(f'Second Row: {sales[1]}')

# Get the first column:
print(f'First Column: {sales[:, 0]}')

# Output:
# [100 150 120]

# The : means:
# Take all rows.

# So:
# sales[:, 0]
# means:
# All rows, column 0.

# 3. Selecting a specific value
print(f'First Row, Second Column: {sales[1, 2]}')

# Break it down:
# row = 1
# column = 2

# Because indexing starts at 0:
#           Col 0  Col 1  Col 2
# Row 0       100    200    300
# Row 1       150    250    350
# Row 2       120    220    320

# Therefore:
# sales[1, 2]

# returns:
# 350

# This is exactly the type of indexing you'll frequently encounter with tabular numerical data.

# The most important concept today: axis

# This is one of the most commonly confusing NumPy concepts for beginners.
# Suppose:

sales = np.array([
  [100, 200, 300],
  [150, 250, 350],
  [120, 220, 320]
])

# Think:
#              Columns
#           Jan   Feb   Mar
#         ┌─────┬─────┬─────┐
# Row 0   │ 100 │ 200 │ 300 │
#         ├─────┼─────┼─────┤
# Row 1   │ 150 │ 250 │ 350 │
#         ├─────┼─────┼─────┤
# Row 2   │ 120 │ 220 │ 320 │
#         └─────┴─────┴─────┘

# axis=0

# Think: Work down the rows.

# For example:

aggregate_down_rows = np.sum(sales, axis=0)
print(f'Aggregate down rows: {aggregate_down_rows}')

# Calculate each column:
# Jan = 100 + 150 + 120 = 370
# Feb = 200 + 250 + 220 = 670
# Mar = 300 + 350 + 320 = 970

# Result:
# [370 670 970]

# So:
# axis=0 → column-wise aggregation

# axis=1
# Think: Work across the columns.

aggregate_across_columns = np.sum(sales, axis=1)
print(f'Aggregate across columns: {aggregate_across_columns}')

# Calculate each row:
# Row 0 = 100 + 200 + 300 = 600
# Row 1 = 150 + 250 + 350 = 750
# Row 2 = 120 + 220 + 320 = 660

# Result:
# [600 750 660]

# So:
# axis=1 → row-wise aggregation

# Memorize this
# Code	Meaning
# axis=0	aggregate down rows → result for each column
# axis=1	aggregate across columns → result for each row

# A useful mental model:
# axis=0 ↓
# axis=1 →

# Analyst example: monthly sales

# Suppose we have:

sales = np.array([
  [100, 120, 150, 180],
  [200, 220, 250, 280],
  [150, 170, 190, 210]
])

# Rows represent:
# Employee A
# Employee B
# Employee C

# Columns represent:
# Jan Feb Mar Apr

# Total sales per employee

employee_total = np.sum(sales, axis=1)
print(f'Total Sales per employee: {employee_total}')

# Output:
# [550 950 720]

# Because we calculate across each employee's months.
# Total sales per month

monthly_total = np.sum(sales, axis=0)
print(f'Total Sales per month: {monthly_total}')

# Output:
# [450 510 590 670]

# Because we calculate down each month.
# This is directly analogous to the type of aggregation you'll perform in Pandas.

# Mean with axis
# Same principle.

average_sales_across_months = np.mean(sales, axis=0)
print(f'Average Sales across months: {average_sales_across_months}')

average_sales_per_employee = np.mean(sales, axis=1)
print(f'Average Sales per employee: {average_sales_per_employee}')

# gives the average for each column/month.
# np.mean(sales, axis=1)

# gives the average for each row/employee.
# You can also use:

maximum_sales_across_months = np.max(sales, axis=0)
print(f'Maximum Sales across months: {maximum_sales_across_months}')

minimum_sales_across_months = np.min(sales, axis=0)
print(f'Minimum Sales across months: {minimum_sales_across_months}')

maximum_sales_across_employees = np.max(sales, axis=1)
print(f'Maximum Sales across employees: {maximum_sales_across_employees}')

minimum_sales_across_employees = np.min(sales, axis=1)
print(f'Minimum Sales across employees: {minimum_sales_across_employees}')

# reshape()

# Sometimes your data has the correct number of values but the wrong structure.
# Example:

sales = np.array([100, 200, 300, 400, 500, 600])

# Currently:

one_dimensional_array = sales.shape
print(f'1D array shape: {one_dimensional_array}')

# gives:
# (6,)

# We can reshape it:

converting_into_2D = sales.reshape(2, 3)
print(f'Converting into 2D array shape: {converting_into_2D.shape}')

# Now:
# [[100 200 300]
#  [400 500 600]]

# Shape:

confirming_shape = converting_into_2D.shape
print(f'Confirming shape: {confirming_shape}')

# Meaning:
# 2 rows
# 3 columns

# Important rule
# The total number of elements must remain the same.

# Original:
# 6 elements

# Therefore these are valid:

# sales.reshape(2, 3)
# sales.reshape(3, 2)
# sales.reshape(1, 6)
# sales.reshape(6, 1)

# But:
# sales.reshape(4, 2)

# is invalid because:
# 4 × 2 = 8

# while we only have 6 elements.
# NumPy will raise:
# ValueError

# Using -1 in reshape

# This is very useful.
# Instead of calculating one dimension yourself:

sales.reshape(2, -1)

# NumPy calculates the missing dimension.
# For six values:
# 2 × 3 = 6

# so the result is:
# (2, 3)

# Similarly:
# sales.reshape(-1, 2)

# produces:
# (3, 2)

# Think:
# -1 means “NumPy, calculate this dimension for me.”

# Flattening a 2D array
# Suppose:

sales = np.array([
  [100, 200, 300],
  [400, 500, 600]
])

# We can turn it back into one dimension.
# flatten()

flat_sales = sales.flatten()
print(f'Flattened sales: {flat_sales}')

# Result:
# [100 200 300 400 500 600]

# flatten() creates a new array.
# For your Data Analyst level, that's the key point to remember.

# ravel()

flat_sales = sales.ravel()

# It also gives:
# [100 200 300 400 500 600]

# The practical distinction:
# Method	Key idea
# flatten()	returns a copy
# ravel()	returns a flattened view when possible

# You don't need to memorize the deeper memory mechanics yet.
# For interviews, knowing:
# flatten() creates a copy, while ravel() may return a view.
# is sufficient.

# Missing values: np.nan
# Now we get to something extremely important for Data Analysts.
# Real-world datasets frequently contain missing numerical values.
# NumPy represents a missing floating-point value using:
# np.nan

# Example:

sales = np.array([100, 200, np.nan, 400])

# The array contains:
# 100
# 200
# missing
# 400

# Why normal sum() / mean() can become a problem
# Try:

np.mean(sales)

# The result is:
# nan

# Because one value is missing.
# This can be problematic during analysis.
# NumPy provides special functions that ignore NaN values.

# np.nanmean()
np.nanmean(sales)

# It calculates:

(100 + 200 + 400) / 3

# Result:
# 233.333...

# Similarly:

# np.nansum(sales)
# np.nanmin(sales)
# np.nanmax(sales)

# These ignore NaN values.

# Detecting missing values
# This is important:

np.isnan(sales)

# Result:
# [False False  True False]

# This is a Boolean mask.
# Then:

np.sum(np.isnan(sales))

# counts missing values.
# Result:
# 1

# This is a very useful analyst pattern:

missing_count = np.sum(np.isnan(sales))
print(f'Missing values: {missing_count}')

# 2D Boolean filtering
# Suppose:

sales = np.array([
  [100, 200, 300],
  [150, 250, 350],
  [120, 220, 320]
])

# We can create:
mask = sales > 250

# The mask becomes:
# [
#   [False False  True]
#   [False False  True]
#   [False False  True]
# ]

# Then:
masked_sales = sales[mask]
print(f'Masked sales: {masked_sales}')

# returns:
# [300 350 320]

# Notice something important:
# With a 2D array, Boolean indexing can return the matching values as a 1D result.

# Hands-On Exercise:

# Don't just read this lesson. Write and run the code yourself.
# Q1 — 2D fundamentals
# Create:

sales = np.array([
  [100000, 120000, 150000],
  [80000, 95000, 110000],
  [125000, 140000, 160000]
])

# Print:
# - the array
# - shape
# - ndim
# - number of rows
# - number of columns

print(f'Sales Array: {sales}')
print(f'Sales Shape: {sales.shape}')
print(f'Sales Dimension: {sales.ndim}')
print(f'Number of Rows: {sales.shape[0]}')
print(f'Number of Columns: {sales.shape[1]}')

# Q2 — Indexing
# Using the same array:
# 1. Print the first row.
# 2. Print the second column.
# 3. Print the value 160000.
# 4. Print the last row.

# 1. Print the first row.
print(f'First Row: {sales[0]}')

# 2. Print the second column.
print(f'Second Column: {sales[:, 1]}')

# 3. Print the value 160000.
print(f'A particular Value: {sales[2, 2]}')

# 4. Print the last row.
print(f'Last Row: {sales[2]}')

# Q3 — Axis practice
# Calculate:
# 1. Total sales for each employee
# 2. Total sales for each month
# 3. Average sales for each employee
# 4. Maximum sales for each month
# Use the appropriate axis.

# 1. Total sales for each employee
total_sales_of_each_employee = np.sum(sales, axis=1)
print(f'Total Sales for Each Employee: {total_sales_of_each_employee}')

# 2. Total sales for each month
total_sales_for_each_month = np.sum(sales, axis=0)
print(f'Total sales for each month: {total_sales_for_each_month}')

# 3. Average sales for each employee
average_sales_for_each_employee = np.mean(sales, axis=1)
print(f'Average Sales for Each employee: {average_sales_for_each_employee}')

# 4. Maximum sales for each month
maximum_sales_for_each_month = np.mean(sales, axis=0)
print(f'Maximum Sales for each Month: {maximum_sales_for_each_month}')

# Q4 — Reshape
# Create:

sales = np.array([
  10,
  20,
  30,
  40,
  50,
  60,
  70,
  80
])

# Then:
# 1. Print its original shape.
# 2. Reshape it into 2 rows × 4 columns.
# 3. Reshape it into 4 rows × 2 columns.
# 4. Reshape it into 2 rows using -1.

# 1. Print its original shape.
original_shape = sales.shape
print(f'Original Shape: {original_shape}')

# 2. Reshape it into 2 rows × 4 columns.
reshape_2_x_4 = sales.reshape(2, 4)
print(f'Reshaped into 2 by 4: {reshape_2_x_4}')

# 3. Reshape it into 4 rows × 2 columns.
reshape_4_x_2 = sales.reshape(4, 2)
print(f'Reshaped into 4 by 2: {reshape_4_x_2}')

# 4. Reshape it into 2 rows using -1.
auto_cal = sales.reshape(2, -1)
print(f'Auto Calculation: {auto_cal}')

# Q5 — Missing values
# Create:

sales = np.array([100, 200, np.nan, 400, np.nan, 600])

# Calculate:
# 1. Number of missing values
# 2. Total sales ignoring missing values
# 3. Average sales ignoring missing values
# 4. Maximum sales ignoring missing values

# 1. Number of missing values
number_of_missing_values = np.sum(np.isnan(sales))
print(f'Number of Missing Values: {number_of_missing_values}')

# 2. Total sales ignoring missing values
total_sales_ignoring_missing_values = np.nansum(sales)
print(f'Total Sales Ignoring Missing Values: {total_sales_ignoring_missing_values}')

# 3. Average sales ignoring missing values
average_sales_ignoring_missing_values = np.nanmean(sales)
print(f'Average Sales Ignoring Missing Values: {average_sales_ignoring_missing_values}')

# 4. Maximum sales ignoring missing values
maximum_sale_ignoring_missing_values = np.nanmax(sales)
print(f'Maximum Sales Ignoring Missing Values: {maximum_sale_ignoring_missing_values}')

# Q6 — Analyst mini-project
# Use:

monthly_sales = np.array([
  [85000, 92000, 105000, 115000],
  [78000, 88000, np.nan, 120000],
  [95000, 110000, 125000, 130000]
])

# Assume each row represents a salesperson and each column represents a month.
# Calculate:
# 1. Total sales for each salesperson
# 2. Average sales for each salesperson, ignoring missing values
# 3. Total sales for each month
# 4. Number of missing values
# 5. Highest monthly sales
# 6. All sales values above 100000
# 7. Which salesperson has the highest total sales?

# 1. Total sales for each salesperson
total_sales_of_salesperson = np.nansum(monthly_sales, axis=1)
print(f'Total Sales of Salesperson: {total_sales_of_salesperson}')

# 2. Average sales for each salesperson, ignoring missing values
average_sales_for_salesperson = np.nanmean(monthly_sales, axis=1)
print(f'Average Sales for Each Salesperson: {average_sales_for_salesperson}')

# 3. Total sales for each month
total_sales_for_each_month = np.nansum(monthly_sales, axis=0)
print(f'Total Sales for Each Month: {total_sales_for_each_month}')

# 4. Number of missing values
number_of_missing_values = np.sum(np.isnan(monthly_sales))
print(f'Number of Missing Values: {number_of_missing_values}')

# 5. Highest monthly sales
highest_monthly_sale = np.nanmax(monthly_sales)
print(f'Highest Monthly Sale: {highest_monthly_sale}')

# 6. All sales values above 100000
sales_values_above_100000 = monthly_sales[(monthly_sales > 100000)]
print(f'Sales above 100000: {sales_values_above_100000}')

# 7. Which salesperson has the highest total sales?
highest_salesperson_index = np.nanargmax(total_sales_of_salesperson)
print(f'Salesperson with Highest Total Sales: Salesperson {highest_salesperson_index + 1}')

# I searched for resources online for the np.nanargmax() function and found that it
# returns the indices of the maximum values along an axis, ignoring NaNs. 
# In this case, it helps identify which salesperson has the highest total sales by returning
# the index of the maximum value in the total_sales_of_salesperson array.

# Interview questions
# Answer these without looking back at the lesson:
# 1. What does axis=0 mean when aggregating a 2D NumPy array?
# 2. What does axis=1 mean?
# 3. Why must the dimensions in reshape() be compatible with the total number of elements?
# 4. What is the difference between flatten() and ravel()?
# 5. What is np.nan?
# 6. Why might we use np.nanmean() instead of np.mean()?
# 7. What is the difference between: sales > 100000 and sales[sales > 100000]
# 8. How is NumPy Boolean filtering conceptually similar to SQL WHERE?

# 1. What does axis=0 mean when aggregating a 2D NumPy array?
# axis=0 means to aggregate down the rows, resulting in a value for each column.
# 2. What does axis=1 mean?
# axis=1 means to aggregate across the columns, resulting in a value for each row.
# 3. Why must the dimensions in reshape() be compatible with the total number of elements?
# The total number of elements must remain the same to ensure that all data is preserved and correctly represented in the new shape.
# 4. What is the difference between flatten() and ravel()?
# flatten() returns a copy of the array, while ravel() returns a flattened view when possible, which may not create a new array.
# 5. What is np.nan?
# np.nan represents a missing floating-point value in NumPy.
# 6. Why might we use np.nanmean() instead of np.mean()?
# np.nanmean() ignores NaN values when calculating the mean, providing a valid result even when there are missing values in the data.
# 7. What is the difference between: sales > 100000 and sales[sales > 100000]
# sales > 100000 creates a Boolean mask indicating which elements are greater than 100000
# sales[sales > 100000] uses that Boolean mask to return the actual values that are greater than 100000.
# 8. How is NumPy Boolean filtering conceptually similar to SQL WHERE?
# NumPy Boolean filtering is similar to SQL WHERE in that both allow you to filter data based on specific conditions,
# returning only the rows or elements that meet those conditions.
