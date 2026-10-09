import numpy as np
import pandas as pd

# Adding, Modifying & Deleting Columns in Pandas

# Creating a New Column
# The basic syntax is:
# df["new_column"] = ...

# Example:
# df = pd.DataFrame({
#   "employee": ["Amit", "Priya", "Rahul", "Sneha"],
#   "department": ["IT", "HR", "IT", "Finance"],
#   "salary": [75000, 65000, 90000, 85000]
# })

# Suppose we want annual salary in lakhs:
# df["salary_lakhs"] = df["salary"] / 100000
# print(df)

# Result:
#   employee department  salary  salary_lakhs
# 0 Amit     IT          75000        0.75
# 1 Priya    HR          65000        0.65
# 2 Rahul    IT          90000        0.90
# 3 Sneha    Finance     85000        0.85

# Mental model
# Pandas performs the calculation element by element:
# 75000 → 0.75
# 65000 → 0.65
# 90000 → 0.90
# 85000 → 0.85

# You don't need a Python for loop.
# This is called vectorized operation.

# Creating a Column from Multiple Existing Columns
# Suppose we have:
# df["monthly_salary"] = df["salary"] / 12

# Or:
# df["annual_bonus"] = df["salary"] * 0.10

# Or:
# df["total_compensation"] = df["salary"] + df["annual_bonus"]

# Pandas aligns these Series by their index and performs the operation element-wise.
# For example:
# salary    bonus     total
# 75000     7500      82500
# 65000     6500      71500
# 90000     9000      99000
# 85000     8500      93500

# Creating a Column Using Conditions
# This is extremely important for analysts.
# Suppose we want to classify employees:

# df["salary_level"] = df["salary"] >= 80000

# Result:
# employee   salary   salary_level
# Amit       75000    False
# Priya      65000    False
# Rahul      90000    True
# Sneha      85000    True

# But often we want meaningful labels rather than True/False.
# That's where np.where() becomes useful.

# df["salary_level"] = np.where(
#     df["salary"] >= 80000,
#     "High",
#     "Standard"
# )

# Result:
# Amit     Standard
# Priya    Standard
# Rahul    High
# Sneha    High

# Conceptually:
# condition
#    ↓
# True  → "High"
# False → "Standard"

# This is similar to SQL:
# CASE
#     WHEN salary >= 80000 THEN 'High'
#     ELSE 'Standard'
# END

# Multiple Conditions with np.select()
# For more than two categories, np.select() is useful.

# conditions = [
#   df["salary"] >= 90000,
#   df["salary"] >= 80000,
#   df["salary"] < 80000
# ]

# choices = [
#   "Very High",
#   "High",
#   "Standard"
# ]

# df["salary_level"] = np.select(
#   conditions,
#   choices
# )

# Result:
# Amit     Standard
# Priya    Standard
# Rahul    Very High
# Sneha    High

# Important
# Order matters.
# For Rahul:
# salary = 90000

# Both conditions are technically true:
# salary >= 90000
# salary >= 80000

# np.select() uses the first matching condition.
# Therefore, when conditions overlap, put the most specific/highest threshold first.

# Modifying an Existing Column
# Suppose we want to increase everyone's salary by 5%.

# df["salary"] = df["salary"] * 1.05

# The original values are replaced.
# For example:
# 75000 → 78750
# 65000 → 68250
# 90000 → 94500
# 85000 → 89250

# This is different from creating a new column.

# Create
# df["new_salary"] = df["salary"] * 1.05

# Modify
# df["salary"] = df["salary"] * 1.05

# The second version overwrites the existing column.

# String Column Transformation
# Column operations aren't limited to numbers.
# Suppose:

# df["department"] = df["department"].str.upper()

# Then:
# IT
# HR
# IT
# FINANCE

# You can also use:
# df["employee"] = df["employee"].str.upper()

# Remember:
# df["employee"].str.upper()

# The .str accessor allows Pandas string operations to work on an entire Series.
# Examples:
# df["employee"].str.lower()
# df["employee"].str.strip()
# df["employee"].str.title()
# df["employee"].str.contains("a")

# This is another example of vectorized Pandas operations.

# Creating a Column from String Data
# Suppose we have:

# df["email"] = [
#   "amit@gmail.com",
#   "priya@yahoo.com",
#   "rahul@gmail.com",
#   "sneha@outlook.com"
# ]

# We can extract the domain:
# df["email_domain"] = df["email"].str.split("@").str[1]

# Result:
# amit@gmail.com      → gmail.com
# priya@yahoo.com     → yahoo.com
# rahul@gmail.com     → gmail.com
# sneha@outlook.com   → outlook.com

# This type of transformation is extremely common in data cleaning and exploratory analysis.

# Deleting a Column
# Use:
# df.drop(columns=["email"])

# This returns a new DataFrame.
# It does not modify the original unless you assign it back:
# df = df.drop(columns=["email"])

# You can remove multiple columns:
# df = df.drop(columns=["email", "email_domain"])

# Important distinction
# This:
# df.drop(columns=["email"])
# doesn't permanently change df.

# This:
# df = df.drop(columns=["email"])
# does.

# inplace=True
# You may also see:
# df.drop(columns=["email"], inplace=True)
# This modifies df directly.

# For interview purposes, understand it, but I recommend developing the habit of explicit assignment:
# df = df.drop(columns=["email"])

# It's generally clearer because you can immediately see that the transformed DataFrame is being reassigned.

# Renaming Columns
# Another very common operation:
# df = df.rename(
#   columns={"employee": "employee_name", "salary": "annual_salary"}
# )

# This is useful when raw datasets have poor column names.
# For example:
# Employee Name
# Annual Salary
# Department Name

# might be standardized to:
# employee_name
# annual_salary
# department_name

# This makes downstream analysis easier.

# Checking Your Result
# After modifying columns, don't blindly assume everything worked.
# Useful checks:

# print(df.head())
# print(df.columns)
# print(df.dtypes)
# print(df.shape)

# For a quick structural check:
# df.info()

# Remember from our previous lesson:
# df.info()

# prints information and returns None.
# So don't do:
# print(df.info())

# Analyst Workflow Example
# Imagine a salary dataset:
# employee   department   salary
# Amit       IT           75000
# Priya      HR           65000
# Rahul      IT           90000
# Sneha      Finance      85000

# An analyst might create:
# df["salary_lakhs"] = df["salary"] / 100000

# Then:
# df["salary_level"] = np.where(
#   df["salary"] >= 80000,
#   "High",
#   "Standard"
# )

# Then perhaps:
# df = df.rename(columns={"salary": "annual_salary"})

# And eventually remove unnecessary columns:
# df = df.drop(columns=["salary_level"])

# This is a simple example of:
# raw data → transformation → derived features → cleaned analysis dataset

# SQL Connection
# This lesson maps strongly to SQL.
# Pandas

# df["annual_salary"] = df["monthly_salary"] * 12

# SQL

# SELECT
#     monthly_salary,
#     monthly_salary * 12 AS annual_salary
# FROM employees;

# Pandas conditional column

# df["salary_level"] = np.where(
#     df["salary"] >= 80000,
#     "High",
#     "Standard"
# )

# SQL

# CASE
#     WHEN salary >= 80000 THEN 'High'
#     ELSE 'Standard'
# END AS salary_level

# This connection is worth building because it will make your SQL + Pandas interview preparation reinforce each other.

# Important Interview Traps

# Trap 1 — Forgetting reassignment
# df.drop(columns=["salary"])
# doesn't necessarily change df.

# Use:
# df = df.drop(columns=["salary"])

# or inplace=True.
# Trap 2 — Using a Python loop unnecessarily

# Avoid:
# for salary in df["salary"]:    ...
# when a vectorized Pandas operation can do the job.

# Prefer:
# df["salary_lakhs"] = df["salary"] / 100000

# Trap 3 — Confusing column creation with modification

# df["bonus"] = df["salary"] * 0.10
# creates a new column.

# df["salary"] = df["salary"] * 1.10
# modifies the existing column.

# Trap 4 — Condition ordering
# With:
# np.select()
# the first matching condition wins.

# So this is dangerous:
# conditions = [
#   df["salary"] >= 80000,
#   df["salary"] >= 90000
# ]
# # A salary of ₹95,000 matches the first condition, so it never reaches the second.

# # Prefer:
# conditions = [
#   df["salary"] >= 90000,
#   df["salary"] >= 80000
# ]

# Hands-on Practice
# Use this DataFrame:

df = pd.DataFrame({
  "employee": ["Amit", "Priya", "Rahul", "Sneha", "Vikram"],
  "department": ["IT", "HR", "IT", "Finance", "HR"],
  "salary": [75000, 65000, 90000, 85000, 70000],
  "experience": [2, 1, 5, 4, 3]
})

# Q1 — Create columns
# Create:
# 1. salary_lakhs = salary / 100000
df['salary_lakhs'] = df['salary'] / 100000

# 2. monthly_salary = salary / 12
df['monthly_salary'] = (df['salary'] / 12).round(2)

# 3. annual_bonus = 10% of salary
df['annual_bonus'] = df['salary'] * .10

# 4. total_compensation = salary + annual_bonus
df['total_compensation'] = df['salary'] + df['annual_bonus']

# Q2 — Boolean column
# Create: high_salary
# It should be True when salary is greater than or equal to ₹80,000, otherwise False.

df['high_salary'] = df['salary'] >= 80000

# Q3 — Conditional classification
# Using np.where(), create:
# salary_level

# Rules:
# salary >= 80000 → "High"
# otherwise       → "Standard"

df['salary_level'] = np.where(
  df['salary'] >= 80000,
  'High',
  'Standard'
)

# Q4 — Multiple salary categories
# Using np.select(), create:
# salary_band

# Rules:
# salary >= 90000 → "Very High"
# salary >= 80000 → "High"
# salary < 80000  → "Standard"

# Be careful about the order of conditions.

conditions = [
  df['salary'] >= 90000,
  df['salary'] >= 80000,
  df['salary'] < 80000
]

choices = [
  'Very High',
  'High',
  'Standard'
]

df['salary_band'] = np.select(
  conditions,
  choices,
  default= 'Unknown'
)

# Q5 — String transformation
# Create a new column:
# employee_upper
# containing employee names in uppercase.

# Then create:
# department_lower
# containing departments in lowercase.

df['employee_upper'] = df['employee'].str.upper()
df['department_lower'] = df['department'].str.lower()

# Q6 — Modify an existing column
# Increase every employee's salary by 5%.
# Do this by modifying the existing salary column.
# Then calculate:
# new_salary - old_salary

# Think carefully about how you would preserve the old salary if you needed to calculate the difference.

df['old_salary'] = df['salary']
df['salary'] = df['salary'] * 1.05
df['salary_difference'] = df['salary'] - df['old_salary']

# Q7 — Rename columns
# Rename:
# employee    → employee_name
# salary      → annual_salary
# experience  → experience_years

df = df.rename(
  columns={
    'employee': 'employee_name',
    'salary': 'annual_salary',
    'experience': 'experience_years'
  }
)

# Q8 — Delete columns
# Delete:
# salary_level
# and:
# department_lower
# Use drop().

df = df.drop(columns=['salary_level', 'department_lower'])

# Q9 — Analyst challenge
# Starting from the original DataFrame, create a final DataFrame containing:

# employee
# department
# salary
# experience
# salary_lakhs
# salary_level

# Rules:
# - salary_lakhs = salary / 100000
# - salary_level = "High" if salary >= ₹80,000, otherwise "Standard"
# - Return only employees with at least 3 years of experience
# - Sort nothing yet—we'll learn sorting in a later lesson.

df = df.rename(
  columns={
    'old_salary': 'salary',
    'experience_years': 'experience',
    'employee_name': 'employee'
  }
)

df['salary_lakhs'] = df['salary'] / 100000

df['salary_level'] = np.where(
  df['salary'] >= 80000,
  'High',
  'Standard'
)

final_df = df.loc[
  df['experience'] >= 3,
  ['employee', 'department', 'salary',
  'experience', 'salary_lakhs', 'salary_level']
]

print(final_df)
