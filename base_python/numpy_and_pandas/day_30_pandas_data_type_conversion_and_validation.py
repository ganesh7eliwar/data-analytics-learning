import pandas as pd

# Pandas Data Type Conversion and Validation

# Learning objectives
# By the end of this lesson, you should be able to:
# - Inspect column data types using .dtypes.
# - Convert columns using .astype().
# - Convert numeric values stored as strings using pd.to_numeric().
# - Identify invalid values during conversion.
# - Validate that columns have the expected data types.

# Concept 1: Inspect data types with .dtypes

# Simple definition: A data type tells you what kind of value
# a column contains, such as text, integers, or decimal numbers.
# Technical definition: Pandas assigns a dtype to each Series,
# which determines how its values are represented and which operations are appropriate.

# Why it matters
# A sales column might contain numbers stored as strings.
# If you calculate totals without cleaning the data, you may encounter errors
# or get results that don't represent the intended numerical calculation.

# Syntax
# df.dtypes

# Example
sales = pd.DataFrame({
  "order_id": ["101", "102", "103"],
  "sales": ["4500", "6200", "5100"],
  "region": ["Pune", "Mumbai", "Hyderabad"]
})

# print(sales.dtypes)

# Expected output:
# order_id    object
# sales       object
# region      object
# dtype: object

# Here, order_id and sales contain text values, so Pandas represents both columns as object in this example.
# Important: A column's dtype does not always tell you what its values mean.
# For example, an order ID may look numeric, but it is usually an identifier rather than a quantity to calculate.

# Concept 2: Convert data types using .astype()
# Definition: .astype() converts a Series or DataFrame to a specified data type when the values are compatible.

# Syntax
# df["column"] = df["column"].astype(target_dtype)

# Common target dtypes for this lesson:
# Target dtype    Purpose
# int             Whole numbers
# float           Numbers that may contain decimals
# str             String values

# Example A — Convert sales to integers
sales["sales"] = sales["sales"].astype(int)

# print(sales["sales"])

# Output of the column:
# 0    4500
# 1    6200
# 2    5100
# Name: sales, dtype: int64

# print(f"Output: \n{sales.dtypes}")

# Output: 
# order_id      str
# sales       int64
# region        str
# dtype: object

# The sales column is now an integer column.

# Example B — Convert sales to floats
sales["sales"] = sales["sales"].astype(float)

# print(sales["sales"])

# Output:
# 0    4500.0
# 1    6200.0
# 2    5100.0
# Name: sales, dtype: float64

# Key distinction: .astype() raises an error if a value cannot be converted to the requested type.
# For example, "unknown" cannot be converted directly to an integer.

# Concept 3: Convert numeric values using pd.to_numeric()
# Definition: pd.to_numeric() converts supported values into numeric data, such as integers or floats.
# It is particularly useful when a column contains numeric text and may also contain invalid values.

# Syntax
# pd.to_numeric(data, errors="raise")

# The errors argument controls what happens when a value cannot be converted:
# - "raise" — raise an error; this is the default.
# - "coerce" — convert invalid values to NaN.

# Example A — Convert valid numeric text
sales["sales"] = pd.to_numeric(sales["sales"])

# print(f'Output: \n{sales["sales"]}')

# Output: 
# 0    4500.0
# 1    6200.0
# 2    5100.0
# Name: sales, dtype: float64

# If the column contains "4500", "6200", and "5100", Pandas converts those values to numbers.

# Example B — Handle invalid values

# Consider this dataset:
data = pd.DataFrame({
  "employee": ["Amit", "Priya", "Rahul"],
  "salary": ["45000", "invalid", "52000"]
})

data["salary"] = pd.to_numeric(data["salary"], errors="coerce")

# print(data)

# Output:
#   employee   salary
# 0     Amit  45000.0
# 1    Priya      NaN
# 2    Rahul  52000.0

# The invalid string "invalid" becomes NaN, allowing the valid numeric values to remain usable.
# Important: errors="coerce" does not fix or recover the invalid value.
# It marks it as missing, so you should inspect the resulting missing values rather than silently ignoring them.

# Concept 4: Validate the converted data
# Conversion and validation are different:
# - Conversion changes how values are represented.
# - Validation checks whether the resulting data meets your expectations.
# For example, after converting salaries, you can inspect the dtype and check which values are missing.

# print(f"Output: \n{data.dtypes}")

# Output: 
# employee        str
# salary      float64
# dtype: object

# print(f"Output: \n{data["salary"].isna()}")

# Expected output for the missing-value check:
# 0    False
# 1     True
# 2    False
# Name: salary, dtype: bool

# You can also count the missing values:
# print(f"Output: \n{data['salary'].isna().sum()}")

# Output:
# 1
# This tells you that one salary value needs attention.

# Data Analyst workflow
# 1. Inspect
# Check df.dtypes to identify unexpected column types.

# 2. Convert
# Use .astype() for compatible values or pd.to_numeric() for numeric conversion.

# 3. Validate
# Inspect the resulting dtype and use .isna() to identify values that could not be converted.

# Interview questions

# Q1. What is the difference between .astype() and pd.to_numeric()?
# .astype() converts to a specified dtype. pd.to_numeric() is specifically
# for numeric conversion and provides the errors argument to control invalid values.

# Q2. What does errors="coerce" do?
# It converts invalid numeric values to NaN instead of raising a conversion error.

# Q3. How do you check a DataFrame's column data types?
# df.dtypes

# Q4. Why shouldn't every numeric-looking column be converted to an integer?
# Identifiers such as order IDs may look numeric but represent labels,
# not quantities. Their meaning should determine the appropriate data type.

# Hands-on practice

employees = pd.DataFrame({
    "employee_id": ["101", "102", "103", "104"],
    "salary": ["45000", "52000", "invalid", "60000"],
    "department": ["IT", "HR", "Sales", "IT"]
})

# Q1. Inspect data types — 2 points
# Write code to display the data types of all columns in employees.

print(f"Output: \n{employees.dtypes}")

# Output: 
# employee_id    str
# salary         str
# department     str
# dtype: object

# Q2. Convert the employee ID — 2 points
# Convert employee_id to integers and save the result back to the DataFrame.

employees['employee_id'] = employees["employee_id"].astype(int)
print(f"Output: \n{employees.dtypes}")

# Output: 
# employee_id    int64
# salary           str
# department       str
# dtype: object

# Q3. Convert salary values safely — 2 points
# Convert salary to numeric values, making invalid values become NaN.

employees["salary"] = pd.to_numeric(employees["salary"], errors='coerce')
print(f"Output: \n{employees}")

# Output: 
#    employee_id   salary department
# 0          101  45000.0         IT
# 1          102  52000.0         HR
# 2          103      NaN      Sales
# 3          104  60000.0         IT

# Q4. Validate missing values — 2 points
# Write code to display a Boolean Series showing which salary values are missing.

missing_values = employees['salary'].isna()
print(f"Output: \n{missing_values}")

# Output: 
# 0    False
# 1    False
# 2     True
# 3    False
# Name: salary, dtype: bool

# Q5. Predict the output — 2 points
# After performing the conversion in Q3, what is the output of this expression?
# employees["salary"].isna().sum()

print(f"Output: \n{employees['salary'].isna().sum()}")

# Output: 
# 1
