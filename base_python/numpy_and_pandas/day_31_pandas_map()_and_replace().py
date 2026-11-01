import pandas as pd

# Pandas map() and replace()

# Learning objectives
# By the end of this lesson, you should be able to:
# - Use map() to convert values using a dictionary or function.
# - Use replace() to substitute specific values.
# - Choose the appropriate method for common Data Analyst tasks.
# - Understand how these methods handle values that aren't explicitly mapped.

# map() — Transform values in a Series
# Simple definition: map() converts each value in a Series according to a mapping rule.
# Technical definition: Series.map() substitutes each Series value using a dictionary, another Series, or a function.

# Example 1 — Map department IDs to department names

employees = pd.DataFrame({
    "employee": ["Amit", "Priya", "Rahul", "Sneha", "Vikram"],
    "department_id": [10, 20, 10, 30, 20]
})

department_map = {
    10: "IT",
    20: "HR",
    30: "Sales"
}

employees["department"] = employees["department_id"].map(department_map)
print(employees)

# Output
#   employee  department_id department
# 0     Amit             10         IT
# 1    Priya             20         HR
# 2    Rahul             10         IT
# 3    Sneha             30      Sales
# 4   Vikram             20         HR

# How it works
# 1. department_map defines the relationship between IDs and department names.
# 2. .map(department_map) looks up each ID in the dictionary.
# 3. The resulting names are assigned to the new department column.
# This is useful when standardizing category codes, translating product codes, or assigning labels to customer segments.

# Example 2 — Map values using a function
# You can also pass a custom function to map().

employees["employee_upper"] = employees["employee"].map(str.upper)
print(employees[["employee", "employee_upper"]])

# Output
#   employee employee_upper
# 0     Amit           AMIT
# 1    Priya          PRIYA
# 2    Rahul          RAHUL
# 3    Sneha          SNEHA
# 4   Vikram         VIKRAM

# Here, str.upper converts each employee name to uppercase.
# Important: What if a value isn't mapped?

codes = pd.Series([10, 20, 40])
codes.map({10: "IT", 20: "HR", 30: "Sales"})

# Output:
# 0     IT
# 1     HR
# 2    NaN
# dtype: object

# The value 40 is not in the dictionary, so map() returns a missing value (NaN) for it.
# Data Analyst takeaway: Check that your mapping dictionary covers the values in your dataset when unmapped values would be a problem.

# 4. replace() — Substitute specific values
# Simple definition: replace() changes specified values into other values.
# Technical definition: Series.replace() or DataFrame.replace() substitutes values matching the supplied value or mapping rules.

# Example 1 — Replace category labels
# Suppose your dataset uses inconsistent abbreviations.

sales = pd.DataFrame({
    "customer": ["Amit", "Priya", "Rahul", "Sneha"],
    "status": ["P", "C", "P", "C"]
})

sales["status"] = sales["status"].replace({
    "P": "Pending",
    "C": "Completed"
})

print(sales)

# Output
#   customer     status
# 0     Amit    Pending
# 1    Priya  Completed
# 2    Rahul    Pending
# 3    Sneha  Completed

# The dictionary specifies which existing values to substitute.

# Example 2 — Replace one specific value

sales["status"] = sales["status"].replace("Pending", "In Progress")
print(sales)

# Output
#   customer       status
# 0     Amit  In Progress
# 1    Priya    Completed
# 2    Rahul  In Progress
# 3    Sneha    Completed

# Only values matching "Pending" are replaced. Other values remain unchanged.

# Example 3 — Replace values in a DataFrame

sales = pd.DataFrame({
    "region": ["West", "East", "West", "North"],
    "rating": [5, 0, 4, 0]
})

sales = sales.replace(0, -1)
print(sales)

# Output
#   region  rating
# 0   West       5
# 1   East      -1
# 2   West       4
# 3  North      -1

# DataFrame.replace() operates across the DataFrame when used this way, so both 0 values in rating become -1.
# Be careful: replacing zero with -1 is appropriate only if that substitution matches your business rule. Zero may be a valid value.

# 5. map() vs. replace()
# Feature                 map()                                             replace()
# Main purpose            Map every Series value to a corresponding result  Substitute specified values
# Works on                Series                                            Series and DataFrame
# Dictionary example      Unmapped values become NaN                        Unspecified values remain unchanged
# Function support        Yes, can apply a function to each Series value    Primarily value substitution
# Typical use             Department ID → department name                   "P" → "Pending"

# Interview rule of thumb: Use map() when each Series value needs to be translated according to a mapping or function.
# Use replace() when you need to substitute particular values while leaving other values unchanged.

# Hands-on practice

employees = pd.DataFrame({
    "employee": ["Amit", "Priya", "Rahul", "Sneha", "Vikram"],
    "department_id": [10, 20, 10, 30, 40],
    "status": ["A", "I", "A", "I", "A"]
})

# Q1. Map department IDs (2 marks)
# Write a dictionary that maps 10 to "IT", 20 to "HR", and 30 to "Sales". Then use map() to create a department column.

employees['department'] = employees['department_id'].map({10: "IT", 20: "HR", 30: "Sales"})
print(f"Output: \n{employees}")
