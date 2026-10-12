import pandas as pd

# Filtering and Sorting Grouped Data in Pandas
# Level: Beginner → Intermediate · Priority: High for Data Analyst interviews

# Dataset
# We'll continue using our familiar dataset.

sales = pd.DataFrame({
  "department": ["IT", "HR", "IT", "HR", "Sales", "IT"],
  "employee": ["Amit", "Priya", "Rahul", "Sneha", "Vikram", "Neha"],
  "salary": [70000, 60000, 80000, 65000, 75000, 90000]
})

# Concept 1 — Filter grouped summaries

# Suppose your manager asks:
# Which departments have an average salary greater than ₹70,000?
# First, calculate the average salary by department:

avg_salary = sales.groupby("department")["salary"].mean()
# print(avg_salary)

# Output:
# department
# HR       62500.0
# IT       80000.0
# Sales    75000.0

# Now filter the result:
high_salary_depts = avg_salary[avg_salary > 70000]
# print(high_salary_depts)

# Output:
# department
# IT       80000.0
# Sales    75000.0

# How it works:
# - avg_salary > 70000 creates a Boolean condition for each department.
# - avg_salary[...] keeps only the entries where the condition is True.
# - HR is excluded because its average salary is ₹62,500.
# Notice that we are filtering the grouped summary, not the original employee records.

# Concept 2 — Sort grouped summaries
# Suppose your manager asks:
# Rank departments from highest to lowest average salary.

avg_salary = sales.groupby("department")["salary"].mean()
sorted_salary = avg_salary.sort_values(ascending=False)
# print(sorted_salary)

# Output:
# department
# IT       80000.0
# Sales    75000.0
# HR       62500.0

# Understand these arguments:
# Argument	Meaning
# ascending=True	Lowest to highest
# ascending=False	Highest to lowest
# By default, sort_values() sorts in ascending order.
# Specify ascending=False when you need descending order.

# Concept 3 — Filter and sort together
# Let's solve a realistic analyst problem:
# Find departments with average salaries above ₹65,000, ranked from highest to lowest.

summary = sales.groupby("department").agg(
  average_salary=("salary", "mean"),
  total_salary=("salary", "sum"),
  employee_count=("employee", "count")
)
result = summary[summary["average_salary"] > 65000]

result = result.sort_values(
  by="average_salary",
  ascending=False
)
# print(result)

# Expected output:
# department  average_salary  total_salary  employee_count
# IT          80000           240000        3
# Sales       75000           75000         1
# This example combines the previous lesson's .agg() with today's filtering and sorting.

# Important interview distinction — Filter before or after grouping?
# This is an important concept because both approaches are valid, but they answer different questions.

# A. Filter rows before grouping
# Business question: Calculate average salary for employees earning more than ₹70,000.
# filtered_rows = sales[sales["salary"] > 70000]
# result = filtered_rows.groupby("department")["salary"].mean()

# First selects individual employees, then calculates averages using only those employees.

# B. Filter groups after aggregation
# Business question: Find departments whose average salary exceeds ₹70,000.
# avg_salary = sales.groupby("department")["salary"].mean()
# result = avg_salary[avg_salary > 70000]

# First calculates each department's average using its employees, then selects departments based on those averages.

# Interview takeaway: Determine whether the condition applies to individual records or to an aggregated group metric.
# That determines where you apply the filter.

# Practice questions

# Q1. Predict the output
avg_salary = sales.groupby("department")["salary"].mean()
print(avg_salary[avg_salary > 70000])

# Q2. Write code to display departments in order of total salary, highest first.
total_salary = sales.groupby('department')['salary'].sum()
salary_order = total_salary.sort_values(ascending=False)
print(salary_order)

# Q3. Write code to find departments with an average salary below ₹70,000.
average_sal = sales.groupby('department')['salary'].mean()
below_70k = average_sal[average_sal < 70000]
print(below_70k)

# Q4. Write code to calculate total salary and employee count by department, then sort by employee count from highest to lowest.
emp_summary = sales.groupby('department').agg(
  total_salary=('salary', 'sum'),
  employee_count=('employee', 'count')
)
emp_summary = emp_summary.sort_values(
  by='employee_count',
  ascending=False
)
print(emp_summary)
