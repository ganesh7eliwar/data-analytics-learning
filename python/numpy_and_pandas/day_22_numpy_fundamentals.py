import numpy as np  # pyright: ignore[reportMissingImports]

# NumPy Fundamentals

# Why Do Analysts Need NumPy?
# Suppose you have sales:

sales = [100000, 120000, 95000, 150000]

# With a normal Python list, you might write:

increased_sales = [round(sale * 1.10, 2) for sale in sales]
print(increased_sales)

# NumPy lets you express the same transformation much more directly:

sales = np.array([100000, 120000, 95000, 150000])
increased_sales = sales * 1.10
print(increased_sales)

# Result:
# [110000. 132000. 104500. 165000.]

# This is called vectorized computation.

# Instead of explicitly writing:
# "For each sale, multiply by 1.10"

# you tell NumPy:
# "Multiply this entire array by 1.10."

# That distinction becomes very important when working with large datasets.

# Installing/Importing NumPy

# You import NumPy using:

# import numpy as np

# np is the conventional alias.
# You'll see this constantly in Data Analyst code.
# For example:

# import numpy as np
# sales = np.array([100000, 120000, 95000])

# Python List vs NumPy Array
# A Python list:

sales = [100000, 120000, 95000]

# A NumPy array:

sales = np.array([100000, 120000, 95000])

# They may look similar, but their behavior is different.
# Python list
# sales * 2

# produces:
# [100000, 120000, 95000, 100000, 120000, 95000]

# The list is repeated.
# NumPy array

sales = np.array([100000, 120000, 95000])
sales * 2

# produces:
# [200000 240000 190000]

# Each element is multiplied by 2.
# This is one of the first major differences you need to understand.

# Creating a NumPy Array
# Basic:

sales = np.array([100000, 120000, 95000])

# You can inspect it:

print(sales)

# Output:
# [100000 120000  95000]

# And:
print(type(sales))

# Output:
# <class 'numpy.ndarray'>

# The main NumPy array type is:
# ndarray

# Think:
# NumPy array = structured numerical collection designed for efficient numerical operations.

# Array Indexing
# NumPy indexing starts at 0, just like Python lists.

sales = np.array([100000, 120000, 95000, 150000])

# Then:
sales[0]

# gives:
# 100000

sales[2]

# gives:
# 95000

# Negative indexing also works:
sales[-1]

# gives:
# 150000

# So the basic indexing rules you've already learned from lists continue to apply.

# Slicing
# You can slice arrays just like lists:

sales = np.array([100000, 120000, 95000, 150000])
sales[1:3]

# gives:
# [120000  95000]

# Remember:
# start → inclusive
# stop  → exclusive

# So:
# sales[1:3]

# means indexes:
# 1 and 2
# but not 3.

# Vectorized Arithmetic
# This is one of the most important NumPy concepts.

# Suppose:
sales = np.array([100000, 120000, 95000, 150000])

# You can do:

sales + 10000

# Result:
# [110000 130000 105000 160000]

# Every element gets 10000 added.
# Similarly:

sales - 5000

sales * 1.10

sales / 1000

# All operate element-by-element.

# Why This Is Useful for Analysts
# Imagine you need to increase every product price by 8%.

# Python list approach:

prices = [100, 200, 300, 400]
new_prices = [price * 1.08 for price in prices]
print(f'List Method: {new_prices}')

# NumPy:

prices = np.array([100, 200, 300, 400])
new_prices = prices * 1.08
print(f'numpy Method: {new_prices}')

# Much cleaner.
# This becomes particularly valuable when you have thousands or millions of numerical values.

# Operations Between Two Arrays
# Suppose:

sales_2025 = np.array([100, 120, 150, 180])
sales_2026 = np.array([110, 130, 165, 200])

# You can calculate the difference:

print(f'Difference: {sales_2026 - sales_2025}')

# Result:
# [10 10 15 20]

# Percentage growth:
print(f'Percentage Growth: {(sales_2026 - sales_2025) / sales_2025 * 100}')

# Result approximately:
# [10.         8.33333333 10.         11.11111111]

# This is a very realistic analyst use case.

# NumPy Aggregations
# NumPy provides useful aggregation functions.
# Suppose:

sales = np.array([100000, 120000, 95000, 150000])

# Total:
print(f'Total: {np.sum(sales)}')

# Result:
# 465000

# Average:
print(f'Average: {np.mean(sales)}')

# Result:
# 116250.0

# Minimum:
print(f'Maximum: {np.min(sales)}')

# Result:
# 95000

# Maximum:
print(f'Maximum: {np.max(sales)}')

# Result:
# 150000

# Standard deviation:
print(f'Standard Deviation: {np.std(sales)}')

# Built-in Python Functions Also Work
# You can also do:
sum(sales)

# and:
min(sales)

# and:
max(sales)

# So why does NumPy provide:

# np.sum()
# np.min()
# np.max()

# ?
# Because NumPy's functions are designed to work efficiently with
# NumPy arrays and become especially powerful with multidimensional arrays.

# Important Attribute: .shape
# Consider:

sales = np.array([100000, 120000, 95000, 150000])

# Then:
print(f'Sales Dimension: {sales.shape}')

# gives:
# (4,)

# This means:
# The array contains 4 elements along one dimension.

# This becomes much more important with 2D data.
# For example:

data = np.array([
    [100, 200, 300],
    [400, 500, 600]
])

# Then:
print(f'Data Shape: {data.shape}')

# gives:
# (2, 3)

# Meaning:
# 2 rows
# 3 columns
# This is directly relevant when thinking about tabular data.

# .ndim
print(f'Sales Dimension: {sales.ndim}')

# gives:
# 1

# because sales is one-dimensional.
# For:

data = np.array([
  [100, 200, 300],
  [400, 500, 600]
])

print(f'Data Dimension: {data.ndim}')

# gives:
# 2

# So:
# ndim  → number of dimensions
# shape → size along each dimension

# .size
# For:

data = np.array([
  [100, 200, 300],
  [400, 500, 600]
])

print(f'Data Size: {data.size}')

# gives:
# 6

# because there are 6 total elements.
# So remember:
# Attribute	Meaning
# .ndim	Number of dimensions
# .shape	Size of each dimension
# .size	Total number of elements
# These three are worth memorizing.

# Data Types
# NumPy arrays have a data type.

sales = np.array([100000, 120000, 95000])

# You can check:

print(f'Sales Data Type: {sales.dtype}')

# You might see:
# int64

# For:

prices = np.array([10.5, 20.5, 30.5])
print(f'Prices Data Type: {prices.dtype}')

# you might see:
# float64

# This is one difference from Python lists.
# NumPy arrays are designed around efficient, structured numerical data types.

# Why Data Type Matters
# Consider:

sales = np.array([100, 200, 300])

# NumPy recognizes this as integer data.
# If you perform:

print(sales / 2)

# you get floating-point results:
# [50. 100. 150.]

# Data types become especially important when working with:
# - memory
# - numerical calculations
# - missing values
# - Pandas columns
# - large datasets

# Boolean Filtering
# This is extremely important for analytics.
# Suppose:

sales = np.array([50000, 120000, 85000, 150000, 95000])

# You can create a condition:

print(f'Boolean Result: {sales > 100000}')

# Result:
# [False  True False  True False]

# This is called a Boolean mask.
# Now use it to filter:

print(f'Filtering: {sales[sales > 50000]}')

# Result:
# [120000 150000]

# This is extremely important because the same idea appears later in Pandas.

# Multiple Conditions
# Suppose:

sales = np.array([50000, 120000, 85000, 150000, 95000])

# We want sales:
# greater than 80000 AND less than 130000.

# In NumPy, use:

print(f'Booleans with &: {(sales > 80000) & (sales < 130000)}')

# Result:
# Boolean with Logic: [False  True  True False  True]

# Then:
print(f'Filtering with &: {sales[(sales > 80000) & (sales < 130000)]}')

# Result:
# [120000  85000  95000]

# Important
# With NumPy arrays, don't use Python's:
# and
# for element-wise conditions.
# Use:
# &
# for AND.
# And:
# |
# for OR.
# We'll practice this carefully because it's a common Pandas interview mistake.

# NumPy and Pandas
# This is the most important reason we're learning NumPy before Pandas.'

# You'll eventually write:

# import pandas as pd
# df["sales"] * 1.10

# or:
# df[df["sales"] > 100000]

# These operations feel natural because Pandas uses concepts closely related to NumPy's array operations.

# Think:
# Python lists
#      ↓
# NumPy arrays
#      ↓
# Pandas Series
#      ↓
# Pandas DataFrame

# Performance — Why Vectorization Matters
# Suppose you have:
# 10 values

# A Python loop is perfectly fine.
# But imagine:
# 10 million values

# You don't want to automatically write:
# for value in values:    ...

# for every numerical operation.
# NumPy is designed to perform many operations efficiently using optimized numerical routines.
# This is called:
# Vectorization

# For interviews, remember:
# Vectorization means applying an operation to an entire array/collection without explicitly writing a Python-level loop for each element.

# You don't need to claim that vectorized code is always faster in every possible situation.'
# 'The practical point is that NumPy's operations are optimized for numerical array computation.

# Hands-On Practice

# Q1 — Create an Array
# Create a NumPy array:
# 100000
# 120000
# 95000
# 150000
# 85000

# Print:
# - the array
# - its type
# - its number of dimensions
# - its shape
# - its total size
# - its data type

data = np.array([100000, 120000, 95000, 150000, 85000])

print(f'Data: {data}')
print(f'Type: {type(data)}')
print(f'Number of Dimensions: {data.ndim}')
print(f'Shape: {data.shape}')
print(f'Size: {data.size}')
print(f'Data Type: {data.dtype}')

# Q2 — Basic Calculations
# Using the same array, calculate:
# - total sales
# - average sales
# - minimum sales
# - maximum sales
# Use NumPy functions.

print(f'Total Sales: {np.sum(data)}')
print(f'Average Sales: {np.mean(data)}')
print(f'Minimum Sales: {np.min(data)}')
print(f'Maximum Sales: {np.max(data)}')

# Q3 — Vectorized Transformation
# Given:

prices = np.array([100, 200, 300, 400])

# Increase every price by 10%.
# Expected:
# [110. 220. 330. 440.]
# Do not use a for loop.

increased_prices = prices * 1.10
print(f'Increased Prices: {increased_prices}')

# Q4 — Year-over-Year Analysis
# Given:

sales_2025 = np.array([100, 120, 150, 180])
sales_2026 = np.array([110, 130, 165, 200])

# Calculate:
# 1. Absolute difference
# 2. Percentage growth
# Expected percentage growth approximately:
# [10.00, 8.33, 10.00, 11.11]

absolute_difference = sales_2026 - sales_2025
percentage_growth = (sales_2026 - sales_2025) / sales_2025 * 100

print(f'Absolute Difference: {absolute_difference}')
print(f'Percentage Growth: {np.round(percentage_growth, 2)}')

# Boolean Filtering
# Given:

sales = np.array([50000, 120000, 85000, 150000, 95000])

# Return only sales greater than 100000.
# Expected:
# [120000 150000]

aggregate_sales = sales[(sales > 100000)]
print(f'Sales Greater Than 100000: {aggregate_sales}')

# Multiple Conditions
# Using the same array, return sales:
# greater than 80000 AND less than 130000.

# Expected:
# [120000 85000 95000]

# Use NumPy's element-wise operators.

sales_threshold = sales[(sales > 80000) & (sales < 130000)]
print(f'Sales Between 80000 and 1300000: {sales_threshold}')

# Intermediate Challenge
# You have monthly sales:

monthly_sales = np.array([
  85000,
  92000,
  105000,
  115000,
  98000,
  125000,
  130000,
  118000,
  99000,
  140000,
  150000,
  160000
])

# Write code to calculate:
# 1. Total annual sales
# 2. Average monthly sales
# 3. Highest monthly sales
# 4. Lowest monthly sales
# 5. Number of months with sales above 100000
# 6. All months with sales above 100000
# Do this using NumPy operations rather than explicit loops.

sales_above_100000 = monthly_sales[(monthly_sales > 100000)]

print(f'Total Annual Sales: {np.sum(monthly_sales)}')
print(f'Average Monthly Sales: {np.mean(monthly_sales)}')
print(f'Highest Monthly Sales: {np.max(monthly_sales)}')
print(f'Lowest Monthly Sales: {np.min(monthly_sales)}')
print(f'Number of months with sales above 100000: {len(sales_above_100000)}')
print(f'All months with sales above 100000: {sales_above_100000}')

# Interview Challenge
# Imagine an interviewer gives you:

sales = np.array([45000, 120000, 85000, 150000, 95000, 200000])

# and asks:
# Find the sales values that are greater than 100000 and less than 180000.

# Then explain:
# 1. What is a Boolean mask?
# 2. Why do we use & rather than and?
# 3. What does this expression produce?
# (sales > 100000) & (sales < 180000)
# 4. How does this concept relate to filtering in SQL?
# 5. Why might vectorized NumPy operations be preferable to explicit Python loops for large numerical datasets?

# Answers:

# 1. Boolean Mask returns True or False based on the given condition of the given array.
# 2. for element-wise condition.
# 3. This expression gives sales which are greater than 100000 and less than 180000.
# 4. This concept relates to WHERE clause in SQL through which we can filter records.
# 5. Python loops are useful when there are less rows to handle. For data that is in millions of rows vectorized Numpy operations are preferable.
