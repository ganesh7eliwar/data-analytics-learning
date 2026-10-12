import pandas as pd

# Pandas merge()

# Definition
# Simple definition: merge() combines two Pandas DataFrames using a common column, similar to joining tables in SQL.
# Technical definition: pandas.merge() performs a database-style join between two DataFrames based on one or more shared key columns or indexes.
# Why is it important for Data Analysts?
# Real-world data is often stored in separate tables. For example:
# - One table contains employee details.
# - Another table contains department names.
# - You combine them to create a single report.
# This is useful for sales reports, customer analysis, employee reporting, and combining datasets from different sources.

# Syntax
# pd.merge(
#   left,
#   right,
#   on="common_column",
#   how="inner"
# )

# Parameter	Meaning
# left    The first DataFrame
# right   The second DataFrame
# on      The common column used to match rows
# how     The type of join to perform
# We'll learn the how options one at a time.

# Example dataset
# Suppose we have two DataFrames.
# DataFrame 1 — employees
# employee_id    employee    department_id
# 101            Amit        10
# 102            Priya       20
# 103            Rahul       10
# 104            Sneha       30

# DataFrame 2 — departments
# department_id     department_name
# 10                IT
# 20                HR
# 40                Finance

# Notice that department 30 is missing from the second DataFrame, while department 40 has no employee listed in the first DataFrame.
# Let's create these DataFrames:

employees = pd.DataFrame({
  "employee_id": [101, 102, 103, 104],
  "employee": ["Amit", "Priya", "Rahul", "Sneha"],
  "department_id": [10, 20, 10, 30]
})

departments = pd.DataFrame({
  "department_id": [10, 20, 40],
  "department_name": ["IT", "HR", "Finance"]
})

# First join: how="inner"
# result = pd.merge(
#   employees,
#   departments,
#   on="department_id",
#   how="inner"
# )
# print(result)

# Output:
# employee_id     employee    department_id    department_name
# 101             Amit        10               IT
# 102             Priya       20               HR
# 103             Rahul       10               IT

# How does it work?
# An inner join keeps only rows where the key exists in both DataFrames.
# - Amit matches department 10 → IT.
# - Priya matches department 20 → HR.
# - Rahul matches department 10 → IT.
# - Sneha's department 30 has no match, so she is excluded.
# - Finance (40) has no matching employee, so it is excluded.

# Notice that Amit and Rahul both belong to IT, so both employees appear.
# The merge does not automatically remove duplicate department values when multiple employees share the same department.

# Four join types to remember

# Inner join — how="inner"
# Keeps only matching keys from both DataFrames.

# Left join — how="left"
# Keeps every row from the left DataFrame and adds matching information from the right.
# Unmatched values from the right become NaN.

# Right join — how="right"
# Keeps every row from the right DataFrame and adds matching information from the left.

# Outer join — how="outer"
# Keeps all keys from both DataFrames. Unmatched columns contain NaN.

# Interview tip: merge() vs SQL JOIN
# The concepts are closely related:

# SELECT
#   *
# FROM
#   employees e
# INNER JOIN
#   departments d
# ON
#   e.department_id = d.department_id;

# The Pandas equivalent is:
# pd.merge(
#   employees,
#   departments,
#   on="department_id",
#   how="inner"
# )

# Both match rows using department_id. In Pandas, the default join type is inner,
# but specifying how explicitly makes your intention clearer.

# Q1. Code writing (3 points)
# Write the Pandas code to merge employees and departments using a left join on department_id.

emp_left_join = pd.merge(
  employees,
  departments,
  on='department_id',
  how='left'
)

print(emp_left_join)
