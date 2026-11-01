import pandas as pd

# Pandas apply() and custom functions

# Learning objectives
# By the end of this lesson, you should be able to:
# - Explain what apply() does and when to use it.
# - Apply a function to every value in a Series.
# - Create and use your own custom Python function with Pandas.
# - Apply a function row by row using axis=1.

# 1. Definition
# Simple definition: apply() lets you run a function on values in
# a Pandas Series or along rows or columns of a DataFrame.

# Technical definition: Series.apply() applies a function to the values of a Series,
# while DataFrame.apply() applies a function along a specified axis.

# Why it matters for a Data Analyst: You may need to classify salaries,
# calculate custom metrics, assign customer categories, or
# implement business rules that are more complicated than a simple built-in operation.

# 2. Syntax and parameters
# A. Apply a function to a Series
# series.apply(function)

# B. Apply a function to a DataFrame
# df.apply(function, axis=0)
# df.apply(function, axis=1)

# Parameter     Meaning
# function      The function you want Pandas to apply
# axis=0        Apply the function to each column
# axis=1        Apply the function to each row

# For a Series, apply() operates on each value.
# For a DataFrame, the default axis=0 passes each column to the function;
# axis=1 passes each row.

# 3. Example 1 — Apply a custom function to a column
# Suppose you need to classify employees based on their salary.

employees = pd.DataFrame({
  "employee": ["Amit", "Priya", "Rahul", "Sneha"],
  "salary": [45000, 60000, 80000, 100000]
})

def salary_category(salary):
  if salary >= 80000:
    return "High"
  else:
    return "Standard"
  
employees["category"] = employees["salary"].apply(salary_category)
# print(employees)

# Output
#   employee  salary  category
# 0     Amit   45000  Standard
# 1    Priya   60000  Standard
# 2    Rahul   80000      High
# 3    Sneha  100000      High

# How it works
# 1. def salary_category(salary): defines a custom function.
# 2. The function receives one salary value at a time.
# 3. if/else determines the category.
# 4. return sends the category back to the caller.
# 5. .apply(salary_category) applies the function to each salary.
# 6. Assignment stores the results in the new category column.

# Notice that we pass salary_category without parentheses.
# We give Pandas the function itself, rather than calling it once.

# 4. Example 2 — Calculate a bonus using apply()
# Imagine a company pays a 10% bonus to employees earning at least ₹80,000 and a 5% bonus to everyone else.

def calculate_bonus(salary):
  if salary >= 80000:
    return salary * 0.10
  else:
    return salary * 0.05

employees["bonus"] = employees["salary"].apply(calculate_bonus)
# print(employees[["employee", "salary", "bonus"]])

# Output
#   employee  salary    bonus
# 0     Amit   45000   2250.0
# 1    Priya   60000   3000.0
# 2    Rahul   80000   8000.0
# 3    Sneha  100000  10000.0

# This is a practical example of translating a business rule into a reusable function.

# 5. Example 3 — Use apply() row by row
# Sometimes a calculation depends on multiple columns from the same employee.

employees["total_compensation"] = employees.apply(lambda row: row["salary"] + row["bonus"],axis=1)
# print(employees[["employee", "salary", "bonus", "total_compensation"]])

# Output
#   employee  salary    bonus  total_compensation
# 0     Amit   45000   2250.0             47250.0
# 1    Priya   60000   3000.0             63000.0
# 2    Rahul   80000   8000.0             88000.0
# 3    Sneha  100000  10000.0            110000.0

# Here:
# - axis=1 means process one row at a time.
# - row["salary"] retrieves the salary from that row.
# - row["bonus"] retrieves the bonus from that row.
# - The function returns their sum for each employee.

# The lambda expression is a small anonymous function.
# For this lesson, focus on understanding how the row is used and why axis=1 is necessary.

# 6. apply() versus a custom function
# These are related, but not the same thing.

# Term              Purpose
# Custom function   Defines the logic you want to execute using def
# apply()           Applies that logic to Series values or DataFrame rows/columns
# return            Sends the result back from the function

# A custom function can exist without Pandas. apply() is useful when you want Pandas to use a function across your data.

# Interview tip: If asked why you use apply(), explain that it is useful for
# applying custom business logic when a simple built-in operation does not
# express the required calculation clearly. For straightforward numerical calculations,
# built-in Pandas operations are often simpler and faster than row-wise apply().

# Hands-on practice

employees = pd.DataFrame({
    "employee": ["Amit", "Priya", "Rahul", "Sneha", "Vikram"],
    "salary": [40000, 55000, 75000, 90000, 100000],
    "experience": [1, 3, 5, 7, 9]
})

# Q1. Create a custom function (2 marks)
# Write a function called experience_category(experience) that returns "Experienced"
# when experience is at least 5 years; otherwise, it returns "Beginner".

def experience_category(experience):
  if experience >= 5:
    return 'Experienced'
  else:
    return 'Beginner'

# employees['experience_category'] = employees['experience'].apply(experience_category)
# print(f"Output: \n{employees}")

# Q2. Apply a function (2 marks)
# Using your function from Q1, create a new column named experience_level in employees. Write the code.

employees['experience_level'] = employees['experience'].apply(experience_category)
print(f"Output: \n{employees}")

# Output: 
#   employee  salary  experience experience_level
# 0     Amit   40000           1         Beginner
# 1    Priya   55000           3         Beginner
# 2    Rahul   75000           5      Experienced
# 3    Sneha   90000           7      Experienced
# 4   Vikram  100000           9      Experienced

# Q3. Predict the output (2 marks)
# If the function below is applied to the salary column, what values will it return, in order?

def salary_bonus(salary):
  if salary >= 75000:
    return salary * 0.10
  else:
    return salary * 0.05
  
print(f"Output: \n{employees['salary'].apply(salary_bonus)}")

# Output: 
# 0     2000.0
# 1     2750.0
# 2     7500.0
# 3     9000.0
# 4    10000.0
# Name: salary, dtype: float64

# Q4. Apply a custom calculation (2 marks)
# Write code to create a column named adjusted_salary, adding ₹5,000 to every salary using a custom function and .apply().

def add_salary(salary):

  adj_salary = salary + 5000
  return adj_salary

employees['adjusted_salary'] = employees['salary'].apply(add_salary)
print(f"Output: \n{employees[['employee', 'salary', 'adjusted_salary']]}")

# Output: 
#   employee  salary  adjusted_salary
# 0     Amit   40000            45000
# 1    Priya   55000            60000
# 2    Rahul   75000            80000
# 3    Sneha   90000            95000
# 4   Vikram  100000           105000
