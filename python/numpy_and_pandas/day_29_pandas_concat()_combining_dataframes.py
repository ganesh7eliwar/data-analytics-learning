import pandas as pd

# Pandas concat(): Combining DataFrames

# Definition

# Simple definition: pd.concat() combines two or more DataFrames by stacking them vertically or placing them side by side.
# Technical definition: pandas.concat() concatenates Pandas objects along a specified axis, aligning the other axis by its labels.

# Why is it important for Data Analysts?
# Imagine receiving monthly sales files from January, February, and March.
# Each file has the same columns, and you need to combine them into one dataset for analysis.

# concat() is useful for:
# - Combining monthly or quarterly reports.
# - Appending data from multiple regions.
# - Combining datasets that have the same structure.
# - Placing related columns side by side when appropriate.

# Syntax
# pd.concat(
#   [df1, df2],
#   axis=0,
#   ignore_index=False
# )

# Parameter	Meaning
# [df1, df2]          A list of DataFrames to combine
# axis=0              Combine vertically, adding rows
# axis=1              Combine horizontally, adding columns
# ignore_index=True   Create a fresh sequential row index

# We'll focus on axis and ignore_index in this lesson.

# Vertical concatenation — axis=0
# Suppose two monthly sales reports have the same columns.
jan_sales = pd.DataFrame({
  "employee": ["Amit", "Priya"],
  "sales": [50000, 60000]
})

feb_sales = pd.DataFrame({
	"employee": ["Rahul", "Sneha"],
  "sales": [70000, 65000]
})

# The first DataFrame contains January data, and the second contains February data.

result = pd.concat(
  [jan_sales, feb_sales],
  axis=0,
  ignore_index=True)

# print(result)

# Output:
#   employee    sales
# 0     Amit    50000
# 1    Priya    60000
# 2    Rahul    70000
# 3    Sneha    65000

# The rows from February are added below the January rows.
# Why use ignore_index=True?

# Without it, Pandas retains the original row indexes from each DataFrame.
# With ignore_index=True, it creates a new index from 0 to 3.

# This is often convenient when combining separate files into one dataset.

# Horizontal concatenation — axis=1
# Now suppose we have two DataFrames containing information
# for the same employees, in the same row order.

employee_names = pd.DataFrame({
  "employee": ["Amit", "Priya", "Rahul"]
})

employee_sales = pd.DataFrame({
  "sales": [50000, 60000, 70000]
})

result = pd.concat(
  [employee_names, employee_sales],
  axis=1
)

# print(result)

# Output:
#   employee    sales
# 0     Amit    50000
# 1    Priya    60000
# 2    Rahul    70000

# Here, the columns are placed side by side.
# Important: axis=1 aligns rows by their index labels,
# not by matching employee names.
# The example works as expected because both DataFrames have matching indexes in the same order

# What if the DataFrames have different columns?
# Consider two reports:

df1 = pd.DataFrame({
	"employee": ["Amit", "Priya"],
  "sales": [50000, 60000]
})

df2 = pd.DataFrame({
	"employee": ["Rahul", "Sneha"],
  "department": ["IT", "HR"]
})

# Concatenate vertically:

result = pd.concat(
	[df1, df2],
  ignore_index=True
)

# print(result)

# Output:
#   employee    sales    department
# 0     Amit    50000           NaN
# 1    Priya    60000           NaN
# 2    Rahul      NaN            IT
# 3    Sneha      NaN            HR

# Pandas keeps all columns and fills missing values with NaN where a DataFrame doesn't contain a column.

# concat() vs merge()
# This distinction is important in interviews.

# Feature               pd.concat()                       pd.merge()
# Main purpose          Combine objects along an axis     Join rows using matching keys
# Typical use           Stack monthly reports             Combine employee and department details
# Main controls         axis, ignore_index                on, left_on, right_on, how
# Matches key values?   Not by default                    Yes, based on the specified join keys

# Memory aid: concat() stacks; merge() matches.

# Hands-on practice
# Q1. Code writing (3 points)
# Write the code to concatenate jan_sales and feb_sales vertically and reset the index.

result = pd.concat(
  [jan_sales, feb_sales],
  axis=0,
  ignore_index=True
)

print(result)
