import pandas as pd

# Detecting and Removing Duplicate Data in Pandas

# What is duplicate data?

# What is duplicate data?
# Simple definition: Duplicate data occurs when the same record appears more than once in a dataset.
# Technical definition: In Pandas, duplicate rows are rows whose values match an earlier
# row across all columns—or across a specified subset of columns.

# Why this matters for Data Analysts:
# - Duplicate transactions can inflate revenue.
# - Duplicate customer records can overstate the number of customers.
# - Duplicate employee records can distort headcount reports.
# - Removing duplicates incorrectly can cause legitimate records to be lost.

# duplicated() — identify duplicates
# Let's use an employee dataset:

employees = pd.DataFrame({
	"employee_id": [101, 102, 103, 102, 104],
  "employee": ["Amit", "Priya", "Rahul", "Priya", "Sneha"],
  "department": ["IT", "HR", "IT", "HR", "Sales"]
})

print(employees)

# Output:
# 	employee_id employee  department
# 0         101     Amit          IT
# 1         102    Priya          HR
# 2         103    Rahul          IT
# 3         102    Priya          HR
# 4         104    Sneha       Sales

# Rows at indexes 1 and 3 are identical.
# Syntax
# df.duplicated()

# Example:
# print(employees.duplicated())

# Output:
# 0    False
# 1    False
# 2    False
# 3     True
# 4    False
# dtype: bool

# How to interpret it:
# - False: This row has not appeared before.
# - True: This row duplicates an earlier row.
# - By default, duplicated() marks the second and subsequent occurrences as duplicates, not the first.

# You can count duplicate rows using:
# print(employees.duplicated().sum())

# Output:
# 1

# This works because True is counted as 1 and False as 0.

# drop_duplicates() — remove duplicate rows

# Syntax
# df.drop_duplicates()

# Example:

cleaned_employees = employees.drop_duplicates()
print(cleaned_employees)

# Output:
#     employee_id   employee    department
# 0           101       Amit            IT
# 1           102      Priya            HR
# 2           103      Rahul            IT
# 4           104      Sneha         Sales

# The duplicate row at index 3 is removed. Notice that the original index labels remain;
# drop_duplicates() does not automatically reset the index. To save the cleaned result, assign it back:

# employees = employees.drop_duplicates()

# This updates the variable employees to refer to the deduplicated DataFrame.

# subset — check duplicates using selected columns

# Sometimes, two rows have different details but share the same employee ID.
# You may want to identify those records based only on employee_id.

# print(employees.duplicated(subset=["employee_id"]))

# For a clear example, use the original dataset again:

employees = pd.DataFrame({
  "employee_id": [101, 102, 103, 102, 104],
  "employee": ["Amit", "Priya", "Rahul", "Priya", "Sneha"],
  "department": ["IT", "HR", "IT", "Finance", "Sales"]
})

print(employees.duplicated(subset=["employee_id"]))

# Output:
# 0    False
# 1    False
# 2    False
# 3     True
# 4    False
# dtype: bool

# Although Priya's department differs between rows 1 and 3, the employee ID is the same.
# Because the check uses only employee_id, row 3 is flagged as a duplicate.
# You can also use multiple columns:

print(employees.duplicated(subset=["employee_id", "department"]))

# A row is flagged only if the combination of employee_id and department has already appeared.
# Important: subset changes how duplicates are identified. It does not mean the remaining columns must match.

# keep — control which occurrence is retained

# Both duplicated() and drop_duplicates() support the keep argument.
# keep="first"

# Default
# Keep the first occurrence; mark or remove later occurrences.

# keep="last"

# Keep the last occurrence; mark or remove earlier occurrences.

# keep=False

# Mark or remove all occurrences of duplicate values, including the first.

# Example:

df = pd.DataFrame(
  {"customer": ["Amit", "Priya", "Priya", "Rahul"]}
)
print(df.duplicated(keep="last"))

# Output:
# 0    False
# 1     True
# 2    False
# 3    False
# dtype: bool

# The second occurrence of Priya is retained, so the earlier occurrence is marked True.
# To remove all occurrences of duplicated customer names:

print(df.drop_duplicates(keep=False))

# Output:
#   customer
# 0 Amit
# 3 Rahul

# Both Priya rows are removed because the name appears more than once.

# Interview-ready comparison
# Method                  Purpose
# duplicated()            Returns Boolean indicators for duplicate rows
# drop_duplicates()       Returns a DataFrame with duplicate rows removed
# subset=["column"]       Checks duplicates using selected column(s)
# keep="first"            Keeps the first occurrence
# keep="last"             Keeps the last occurrence
# keep=False              Marks or removes every occurrence of duplicated values

# A key interview point: duplicate records are not always identical rows.
# For example, the same customer ID may appear in multiple valid transactions.
# Before removing records, determine what defines a duplicate in the business context.

# Hands-on practice
# Use this dataset for all four questions:

sales = pd.DataFrame({
  "order_id": [501, 502, 503, 502, 504],
  "customer": ["Amit", "Priya", "Rahul", "Priya", "Sneha"],
  "region": ["West", "East", "North", "East", "South"]
})

# Q1. (2 marks)
# What is the output of sales.duplicated()? Write all five Boolean values in order.

print(f"Output: \n{sales.duplicated()}")

# Q2. (2 marks)
# Write code to count the number of fully duplicated rows in sales.

print(f"Duplicate Count: \n{sales.duplicated().sum()}")

# Q3. (2 marks)
# Write code to identify duplicate order_id values only, using duplicated(). Do not remove any rows.

print(f"Duplicates in Order ID: \n{sales.duplicated(subset='order_id')}")

# Q4. (2 marks)
# Write code to remove duplicate order_id values while keeping the last occurrence.

remove_duplicates = sales.drop_duplicates(keep='last')
print(remove_duplicates)
