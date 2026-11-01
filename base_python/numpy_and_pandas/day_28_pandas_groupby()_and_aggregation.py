import pandas as pd

# Pandas groupby() and Aggregation
# Level: Beginner → Intermediate · Priority: High for Data Analyst interviews

# Definition:
# Simple definition: groupby() divides data into groups based on a column, allowing you to calculate summaries for each group.
# Technical definition: Pandas groupby() implements the split–apply–combine pattern:
# 1. Split the DataFrame into groups based on one or more keys.
# 2. Apply an aggregation or calculation to each group.
# 3. Combine the results into a summarized output.

# Why is it important?
# Data Analysts regularly answer questions such as:
# - What is the total sales revenue for each department?
# - What is the average salary in each department?
# - How many orders did each customer place?
# - Which product category generates the highest revenue?
# These questions are commonly solved using Pandas groupby() and SQL GROUP BY.

# Dataset and syntax
# Consider this sales dataset:

df = pd.DataFrame({
  "department": ["IT", "HR", "IT", "HR", "Sales"],
  "employee": ["Amit", "Priya", "Rahul", "Sneha", "Vikram"],
  "salary": [70000, 60000, 80000, 65000, 75000]
})

# print(df)

# Basic syntax:
# df.groupby("column_name")["numeric_column"].sum()

# Here, groupby() defines the groups, selecting a column specifies what to summarize,
# and .sum() calculates the total for each group.

# Essential aggregation methods

# .sum()
# Adds values within each group.
# df.groupby("department")["salary"].sum()

# .mean()
# Calculates the average.
# df.groupby("department")["salary"].mean()

# .count()
# Counts non-missing values in the selected column.
# df.groupby("department")["salary"].count()

# .size()
# Counts rows in each group, including rows where other columns contain missing values.
# df.groupby("department").size()

# .nunique()
# Counts distinct values within each group.
# df.groupby("department")["employee"].nunique()

# Interview distinction:
# .count() counts non-null values in a column, while
# .size() counts rows in each group.
# They can return different results when data contains missing values.

# Practical example: Calculate average salary by department
avg_salary = df.groupby("department")["salary"].mean()
# print(avg_salary)

# Output:
# department
# HR       62500.0
# IT       75000.0
# Sales    75000.0
# Name: salary, dtype: float64

# How it works:
# - groupby("department") creates groups for HR, IT, and Sales.
# - ["salary"] selects the salary column.
# - .mean() calculates the average salary in each group.
# - The result is a Pandas Series indexed by department.

# 6. Multiple aggregations in one operation
# A common analyst requirement
# is to calculate total salary, average salary,
# and employee count together.

summary = df.groupby("department").agg(
  total_salary=("salary", "sum"),
  average_salary=("salary", "mean"),
  employee_count=("employee", "count")
)

# print(summary)

# Output:
# department  total_salary  average_salary  employee_count
# HR          125000        62500           2
# IT          150000        75000           2
# Sales       75000         75000           1

# Here, .agg() lets you calculate several metrics at once and assign meaningful names to the output columns.
# Notice that IT and Sales have the same average salary,
# but different total salaries.
# That is why choosing the correct business metric matters.

# Connection with SQL

# The Pandas calculation:
# df.groupby("department")["salary"].mean()

# is equivalent in purpose to this SQL query:
# SELECT
#     department,
#     AVG(salary) AS average_salary
# FROM
#   employees
# GROUP 
#   BY department;

# Both group records by department and calculate an average for each group.

# 9. Hands-on practice
# Use the following dataset for the exercises. Don't use any methods we haven't covered yet.

sales = pd.DataFrame({
  "department": ["IT", "HR", "IT", "HR", "Sales", "IT"],
  "employee": ["Amit", "Priya", "Rahul", "Sneha", "Vikram", "Neha"],
  "salary": [70000, 60000, 80000, 65000, 75000, 90000]
})

# Q1. Predict the output
# print(sales.groupby("department")["salary"].sum())

# Q2. Write code to calculate the average salary for each department.
average_salary = sales.groupby('department')['salary'].mean()
# print(f'Average Salary: \n{average_salary}')

# Q3. Write code to count the number of rows in each department.
number_of_rows = sales.groupby('department').agg(
  employee_count=('employee', 'count')
)
# print(number_of_rows)

department_name = sales.groupby("department").size()
# print(department_name)

# Important interview nuance:
# .count() counts non-missing values in the selected column.
# If you need to count every row in each group, use:

# Q4. Calculate total salary and average salary for each department in one operation.
emp_details = sales.groupby('department').agg(
  total_salary=('salary', 'sum'),
  average_salary=('salary', 'mean')
)
print(emp_details)
