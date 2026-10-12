import pandas as pd

# Pandas merge() with Different Column Names

# left_on and right_on
# 1. Definition
# Sometimes two datasets store the same identifier under different column names.
# For example, one uses employee_id and the other uses emp_id.
# Pandas allows you to specify the matching column from each DataFrame separately.

# Syntax
# pd.merge(
#   left_df,
#   right_df,
#   left_on="column_in_left",
#   right_on="column_in_right",
#   how="inner"
# )

# Parameter	Purpose
# left_on	Column to match in the left DataFrame
# right_on	Column to match in the right DataFrame
# how	Specifies the join type

# Practical example
# Suppose we have these two DataFrames:

# DataFrame 1 — employees
# employee_id	employee
# 101	Amit
# 102	Priya
# 103	Rahul

# DataFrame 2 — salaries
# emp_id	salary
# 101	70000
# 102	60000
# 104	80000

# Notice that employee_id and emp_id refer to the same type of identifier, but have different names.

employees = pd.DataFrame({
  "employee_id": [101, 102, 103],
  "employee": ["Amit", "Priya", "Rahul"]
})

salaries = pd.DataFrame({
  "emp_id": [101, 102, 104],
  "salary": [70000, 60000, 80000]
})

# Now merge them:

# result = pd.merge(
#   employees,
#   salaries,
#   left_on="employee_id",
#   right_on="emp_id",
#   how="inner"
# )

# print(result)

# Output:
# employee_id     employee    emp_id    salary
#         101         Amit       101     70000
#         102        Priya       102     60000

# Why are there two rows? Only IDs 101 and 102 exist in both DataFrames.
# Rahul's ID 103 and salary record ID 104 do not match.
# Notice that both key columns appear in the output because they have different names.

# What if we use a left join?
# result = pd.merge(
#   employees,
#   salaries,
#   left_on="employee_id",
#   right_on="emp_id",
#   how="left"
# )

# Expected output:
# employee_id   employee    emp_id    salary
#         101       Amit       101     70000
#         102      Priya       102     60000
#         103      Rahul       NaN       NaN

# Rahul remains because the left DataFrame's rows are preserved.
# Since his ID has no match in salaries, the right-side columns contain NaN.
# Interview takeaway: Use on when the matching columns share the same name.
# Use left_on and right_on when their names differ.

# Handling overlapping column names
# 1. The problem
# Suppose both DataFrames contain a column named department, but those columns represent different information.

# employees = pd.DataFrame({
#   "employee_id": [101, 102],
#   "department": ["Sales", "IT"]
# })

# targets = pd.DataFrame({
#   "employee_id": [101, 102],
#   "department": ["West", "South"],
#   "target": [50000, 60000]
# })

# We want to merge them using employee_id.

# result = pd.merge(
#   employees,
#   targets,
#   on="employee_id",
#   how="inner"
# )
# print(result)

# Output:
# employee_id    department_x    department_y     target
#         101           Sales            West      50000
#         102              IT           South      60000

# Pandas adds suffixes to overlapping non-key column names to distinguish them:
# - department_x comes from the left DataFrame (employees).
# - department_y comes from the right DataFrame (targets).

# 2. Customize the suffixes
# You can provide more descriptive suffixes using suffixes.

# result = pd.merge(
#   employees,
#   targets,
#   on="employee_id",
#   how="inner",
#   suffixes=("_employee", "_target")
# )

# Expected column names:
# employee_id
# department_employee
# department_target
# target

# This makes the output easier to understand when preparing reports or analyzing data.

# Hands-on practice
# Q1. Code writing (3 points)
# Write the pd.merge() code to combine employees and salaries using employee_id from the left DataFrame
# and emp_id from the right DataFrame, using an inner join.

emp_inner_join = pd.merge(
  employees,
  salaries,
  left_on='employee_id',
  right_on='emp_id',
  how='inner'
)
print(emp_inner_join)

# Q2. When two DataFrames contain the same non-key column name,
# what does Pandas do by default,
# and how can you customize the resulting column names?

# Pandas adds _x and _y by default to overlapping non-key columns. You can customize them using the suffixes parameter.
