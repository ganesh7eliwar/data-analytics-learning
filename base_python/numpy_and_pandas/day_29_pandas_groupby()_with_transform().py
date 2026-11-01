import pandas as pd

# Pandas: groupby() with transform()

# Definition

# Simple definition: transform() calculates a result for each group and
# returns values aligned with the original DataFrame's rows.
# Technical definition: Unlike aggregation, which typically reduces each group to a summary row,
# transform() returns a result with the same number of rows as the original data.

# Why is it important?
# Suppose you want to answer this question:
# For every employee, what is their department's average salary,
# and how does their salary compare with that average?
# A grouped average gives you one result per department.
# transform() lets you place that average beside every employee's record.

sales = pd.DataFrame({
    "department": ["IT", "HR", "IT", "HR", "Sales", "IT"],
    "employee": ["Amit", "Priya", "Rahul", "Sneha", "Vikram", "Neha"],
    "salary": [70000, 60000, 80000, 65000, 75000, 90000]
})

# Aggregation vs. transform()
# A. Using aggregation

# dept_avg = sales.groupby("department")["salary"].mean()
# print(dept_avg)

# Output:
# department
# HR       62500.0
# IT       80000.0
# Sales    75000.0
# Name: salary, dtype: float64

# There are 3 rows of results, one per department.

# B. Using transform()
# sales["department_avg"] = (
#   sales.groupby("department")["salary"].transform("mean")
# )
# print(sales)

# Output:
#   department employee  salary  department_avg
# 0         IT     Amit   70000         80000.0
# 1         HR    Priya   60000         62500.0
# 2         IT    Rahul   80000         80000.0
# 3         HR    Sneha   65000         62500.0
# 4      Sales   Vikram   75000         75000.0
# 5         IT     Neha   90000         80000.0

# Notice that each employee retains their original row,
# and the department average is repeated for everyone in that department.

# Compare each employee's salary with their department average
# Now let's calculate the difference between an employee's salary and their department's average.

# sales["department_avg"] = (
#   sales.groupby("department")["salary"].transform("mean")
# )
# sales["salary_difference"] = (sales["salary"] - sales["department_avg"])
# print(sales[["employee", "department", "salary", "department_avg", "salary_difference"]])

# Expected output:
# Employee  Department  Salary  Department average	Difference
# Amit      IT          70,000  80,000              -10,000
# Priya     HR          60,000  62,500              -2,500
# Rahul     IT          80,000  80,000              0
# Sneha     HR          65,000  62,500              2,500
# Vikram    Sales       75,000  75,000              0
# Neha      IT          90,000  80,000              10,000

# A negative difference means the employee earns less than the department average; a positive difference means they earn more.

# Interview focus: agg() vs. transform()
# Feature           agg()                       transform()
# Main purpose      Summarize groups            Calculate group-level values for original rows
# Typical output    One row per group           Same number of rows as the original data
# Common use case   Total salary by department  Compare each employee with their department average

# Interview-ready answer: "agg() summarizes data at the group level,
# while transform() returns group-based calculations aligned with the original rows.
# I use agg() for department summaries and transform() when I need to compare individual records with group statistics."

# Hands-on Practice:
# Q1. Predict the output
# What will this expression return, and how many values will it contain?
print(sales.groupby("department")["salary"].transform("mean"))

# Q2. Create a department average column
# Write code to create a new column named department_avg containing each employee's department's average salary.
sales['department_avg'] = (
  sales.groupby('department')['salary'].transform('mean')
)
print(sales)

# Q3. Calculate salary differences
# Using the department_avg column from Q2, create a column named salary_difference that calculates
# each employee's salary minus their department's average salary.

sales['salary_difference'] = (sales['salary'] - sales['department_avg'])
print(sales)

# Q4. Explain the difference
# What is the difference between these two expressions?

# sales.groupby("department")["salary"].agg("mean")
# sales.groupby("department")["salary"].transform("mean")

# Explain their output sizes and when you would use each one.

# agg() summarizes each group into a group-level result, whereas transform()
# returns group-based calculations aligned with the original rows, preserving the original row count.