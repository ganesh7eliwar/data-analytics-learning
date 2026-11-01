import pandas as pd

# Pandas missing-value handling

# What are missing values?
# Simple definition: Missing values are data entries that have no recorded value.
# Technical definition: In Pandas, missing data is commonly represented by NaN, None,
# or pd.NA, depending on the data type and context.
# For example, a company's employee dataset might have missing salary or department information.

employees = pd.DataFrame({
  "employee": ["Amit", "Priya", "Rahul", "Sneha"],
  "salary": [70000, None, 80000, None],
  "department": ["IT", "HR", None, "Sales"]
})

# print(employees)

# Output:
#   employee   salary department
# 0     Amit  70000.0         IT
# 1    Priya      NaN         HR
# 2    Rahul  80000.0       None
# 3    Sneha      NaN      Sales

# Notice that Pandas displays missing values as NaN or None here.
# The exact representation can vary with the column's data type.
# Why this matters for Data Analysts: Missing data can affect averages,
# totals, reports, and business decisions.
# You should identify it before deciding whether to retain, replace, or exclude those values.

# isna() — identify missing values
# Definition: isna() checks whether each value is missing.
# Syntax:
# df.isna()

# Example:
# print(employees.isna())

# Output:
#    employee  salary  department
# 0     False   False       False
# 1     False    True       False
# 2     False   False        True
# 3     False    True       False

# Interpretation:
# - True means the value is missing.
# - False means the value is present.
# You can also check a single column:

# print(employees["salary"].isna())

# Output:
# 0    False
# 1     True
# 2    False
# 3     True
# Name: salary, dtype: bool

# This identifies the employees whose salary values are missing.

# notna() — identify available values
# Definition: notna() checks whether each value is present rather than missing. It is the opposite of isna().
# Syntax:
# df.notna()

# Example:
print(employees["salary"].notna())

# Output:
# 0     True
# 1    False
# 2     True
# 3    False
# Name: salary, dtype: bool

# You can use this to select rows with a recorded salary:
employees_with_salary = employees[employees["salary"].notna()]
print(employees_with_salary)

# Output:
#   employee   salary department
# 0     Amit  70000.0         IT
# 2    Rahul  80000.0       None

# This uses Boolean filtering, which you've already learned.

# fillna() — replace missing values
# Definition: fillna() replaces missing values with a value you specify.

# Syntax:
# df.fillna(value)

# Example A: Replace missing values in one column
# Suppose missing salaries should be labelled 0 for a particular reporting task.

employees["salary"] = employees["salary"].fillna(0)
print(employees)

# Output:
#   employee   salary department
# 0     Amit  70000.0         IT
# 1    Priya      0.0         HR
# 2    Rahul  80000.0       None
# 3    Sneha      0.0      Sales

# The assignment is important: fillna() returns a filled result, and assigning it back saves that result in the column.
# Important business caution: Replacing missing salaries with zero can distort averages and reports.
# Choose a replacement based on the meaning of the missing data; zero is not always appropriate.
# Example B: Fill different columns with different values
# You can pass a dictionary to fillna().

employees = pd.DataFrame({
  "employee": ["Amit", "Priya", "Rahul", "Sneha"],
  "salary": [70000, None, 80000, None],
  "department": ["IT", "HR", None, "Sales"]
})

employees = employees.fillna({
  "salary": 0,
  "department": "Unknown"})

print(employees)

# Output:
#   employee   salary department
# 0     Amit  70000.0         IT
# 1    Priya      0.0         HR
# 2    Rahul  80000.0    Unknown
# 3    Sneha      0.0      Sales

# Here:
# - Missing salary values become 0.
# - Missing department values become "Unknown".
# - Existing values remain unchanged.

# Quick comparison

# Method          Purpose                 Result
# isna()          Find missing values     Boolean values
# notna()         Find present values     Boolean values
# fillna(value)   Replace missing values  DataFrame or Series with replacements

# Interview tip: isna() and isnull() are equivalent in Pandas. Likewise, notna() and notnull() are equivalent.

sales = pd.DataFrame({
    "employee": ["Amit", "Priya", "Rahul", "Sneha"],
    "sales": [50000, None, 70000, None],
    "region": ["West", "East", None, "South"]
})

# Hands-on practice
# Q1. (2 marks)
# What will sales["sales"].isna() return? Write the Boolean output for all four rows.

print(sales['sales'].isna())

# Output:
# 0    False
# 1     True
# 2    False
# 3     True
# Name: sales, dtype: bool

# Q2. (2 marks)
# Write code to select only the rows where region is not missing.

region_not_missing = sales[sales['region'].notna()]
print(region_not_missing)

# Q3. (2 marks)
# Write code to replace missing values in the sales column with 0 and save the result back into that column.

sales['sales'] = sales['sales'].fillna(0)
print(sales)

# Q4. Write code to fill missing sales values with 0 and missing region values with "Unknown" using a single fillna() call.

sales = sales.fillna({
  'sales': 0,
  'region': 'unknown'
})

print(sales)
