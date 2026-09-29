# Dictionary Methods & Iteration

# The most important methods are:

#   .keys()
#   .values()
#   .items()
#   .update()
#   .pop()
#   .setdefault()

# .keys() — Get All Keys
# Consider:

employee = {
  "name": "Raj",
  "department": "IT",
  "salary": 75000
  }

# You can get the keys using:

print(employee.keys())

# You'll see something like:
# dict_keys(['name', 'department', 'salary'])

# Notice that Python doesn't return a normal list. It returns a dictionary view object.
# You can convert it to a list:

keys = list(employee.keys())
print(keys)

# Output:
# ['name', 'department', 'salary']

# .values() — Get All Values

print(employee.values())

# Output conceptually:

# dict_values(['Raj', 'IT', 75000])

# Convert to a list:

values = list(employee.values())
print(values)

# Output:
# ['Raj', 'IT', 75000]

# This is useful when you care about the data values rather than the field names.

# .items() — Get Key-Value Pairs
# This is one of the most important dictionary methods.

print(employee.items())

# Conceptually:
# dict_items([
#     ('name', 'Raj'),
#     ('department', 'IT'),
#     ('salary', 75000)
# ])

# Each item is a key-value pair.
# You can think of it as:

# ('name', 'Raj')
# ('department', 'IT')
# ('salary', 75000)

# This becomes extremely useful with loops.

# Looping Through Dictionary Keys
# You can write:

for key in employee:
  print(key)

# Output:
# name
# department
# salary

# Important detail
# When you do:

# for key in employee:

# Python iterates over the keys by default.
# You don't need:

# for key in employee.keys():

# although that is also valid.

# Looping Through Values
# If you want the values:

for value in employee.values():
  print(value)

# Output:
# Raj
# IT
# 75000

# Looping Through Key + Value Together
# This is probably the most important pattern from today's lesson:

for key, value in employee.items():
  print(key, value)

# Output:
# name Raj
# department IT
# salary 75000

# Python automatically unpacks each (key, value) pair.
# Conceptually:

# ("name", "Raj")

# becomes:

# key   = "name"
# value = "Raj"

# Then:

# ("department", "IT")

# becomes:

# key   = "department"
# value = "IT"

# This is called tuple unpacking.
# We'll study tuple unpacking more deeply later.

# Data Analyst Example
# Suppose:

sales = {
  "January": 50000,
  "February": 75000,
  "March": 90000
}

# Print every month:

for month in sales:
  print(month)

# Print every sales value:

for amount in sales.values():
  print(amount)

# Print both:

for month, amount in sales.items():
  print(month, amount)

# Output:
# January 50000
# February 75000
# March 90000

# This is already a small analytical workflow.

# Calculating with Dictionary Values
# Because .values() gives you the values, you can use them with functions you've already learned.

total_sales = sum(sales.values())
print(total_sales)

# Output:
# 215000

# Average:

average_sales = round(sum(sales.values()) / len(sales), 2)
print(average_sales)

# This combines:

# - dictionaries
# - .values()
# - sum()
# - len()

# Excellent example of how previous concepts start connecting.

# Finding the Highest Value
# You can use:

highest_sales = max(sales.values())
print(highest_sales)

# Output:
# 90000

# But there's an important question:
# Which month had the highest sales?
# We need the key and value.

for month, amount in sales.items():
  if amount == max(sales.values()):
    print(month, amount)

# Output:
# March 90000

# .update() — Update Multiple Values
# You can update one value:

employee["salary"] = 85000

# Or multiple values using .update():

employee.update({
  "salary": 85000,
  "city": "Mumbai"
})

# Now:

print(employee)

# gives:
# {
#     'name': 'Raj',
#     'department': 'IT',
#     'salary': 85000,
#     'city': 'Mumbai'
# }

# Important behavior
# If the key already exists: .update() changes its value.
# If the key doesn't exist: .update() creates it.

# .pop() — Remove and Return
# You already learned this in the previous lesson.

employee = {
  "name": "Raj",
  "salary": 75000
}

salary = employee.pop("salary")

print(salary)
print(employee)

# Output:
# 75000
# {'name': 'Raj'}

# Again:
# pop() modifies the dictionary and returns the removed value.

# .pop() with a Default
# This is useful when a key may not exist.
# Normally:

employee.pop("city")

# can raise:
# KeyError

# But:
employee.pop("city", "Not Found")

# returns:
# Not Found

# without raising the error.
# So: dictionary.pop(key, default)
# can be useful when processing incomplete records.

# .setdefault() — Important but Subtle
# This method can be confusing initially.
# Suppose:

employee = {
  "name": "Raj",
  "salary": 75000
}

# You write:

employee.setdefault("department", "Not Assigned")

# Because "department" doesn't exist, Python creates it:
# {
#   "name": "Raj",
#   "salary": 75000,
#   "department": "Not Assigned"
# }

# What if the key already exists?

employee.setdefault("salary", 100000)

# Since "salary" already exists, Python doesn't replace it.
# The salary remains:
# 75000

# This is the key idea:
# setdefault() sets a value only if the key doesn't already exist.

# get() vs setdefault()
# This distinction is important.
# get()

employee.get("department", "Not Assigned")

# If missing:
# returns "Not Assigned"

# But it doesn't add the key.
# setdefault()

employee.setdefault("department", "Not Assigned")

# If missing:
# returns "Not Assigned" and adds the key.

# Compare:
# employee = {"name": "Raj"}
# result = employee.get("department", "Unknown")
# print(employee)

# Dictionary remains:
# {'name': 'Raj'}

# Now:
# employee = {"name": "Raj"}
# result = employee.setdefault("department", "Unknown")
# print(employee)

# Dictionary becomes:
# {'name': 'Raj', 'department': 'Unknown'}
# This distinction matters.

# Dictionary Iteration + if
# You can combine everything you've learned.

sales = {
  "January": 50000,
  "February": 120000,
  "March": 75000,
  "April": 150000
}

# Find months above 100000:

for month, amount in sales.items():
  if amount > 100000:
    print(month, amount)

# Output:
# February 120000
# April 150000

# Dictionary Comprehensions — Preview
# Just as lists have comprehensions, dictionaries have them too.
# Suppose:

sales = {
  "January": 50000,
  "February": 75000,
  "March": 90000
}

# You want sales in lakhs.
# You can write:

sales_lakhs = {
  month: amount / 100000
  for month, amount in sales.items()
}

# Result:
# {
#   "January": 0.5,
#   "February": 0.75,
#   "March": 0.9
# }

# General pattern:
# {
#   key_expression: value_expression
#   for key, value in dictionary.items()
# }

# This is called a dictionary comprehension.

# Dictionary Comprehension with Filtering
# You can also filter.

high_sales = {
  month: amount
  for month, amount in sales.items()
  if amount > 75000
}

# # Result:
# {
#   "March": 90000
# }

# This is the dictionary equivalent of the list comprehensions you just learned.

# 🧪 Hands-On Practice
# Q1 — Keys, values, items
# Given:

employee = {
  "name": "Raj",
  "department": "IT",
  "salary": 75000
}

# Write code to print:
# 1. All keys
# 2. All values
# 3. All key-value pairs

# All keys:

for key in employee:
  print(key)

# All values

for value in employee.values():
  print(value)

# All key-value pairs

for key, value in employee.items():
  print(key, value)

# Q2 — Dictionary iteration
# Given:

sales = {
  "January": 50000,
  "February": 75000,
  "March": 90000
}

# Use a for loop to print:
  
# January 50000
# February 75000
# March 90000

# Use .items().

for month, sale in sales.items():
  print(month, sale)

# Q3 — Calculate total and average
# Using:

sales = {
  "January": 50000,
  "February": 75000,
  "March": 90000
}

# Calculate:
# 1. Total sales
# 2. Average monthly sales
# Use .values().

total_sales = sum(sales.values())
average_monthly_sales = round(sum(sales.values()) / len(sales), 2)

print('Total Sales:', total_sales)
print('Average Monthly Sales:', average_monthly_sales)

# Q4 — Filter dictionary records
# Given:

sales = {
  "January": 50000,
  "February": 120000,
  "March": 75000,
  "April": 150000
}

# Print only the months where sales are greater than 100000.
# Expected:

# February 120000
# April 150000

for month, sale in sales.items():
  if sale > 100000:
    print(month, sale)

# Q5 — .update()
# Given:

employee = {
  "name": "Raj",
  "salary": 75000
}

# Use .update() to:
# - change salary to 85000
# - add department "IT"
# - add city "Mumbai"
# Print the final dictionary.

employee.update({
  "salary" : 85000,
  "department" : 'IT',
  'city' : 'Mumbai'
})

print(employee)

# Q6 — .setdefault()
# Given:

employee = {
  "name": "Amit",
  "salary": 70000
}

# Use setdefault() to add:
# department → "Not Assigned"

# Then try:
# employee.setdefault("salary", 100000)

# Print the final dictionary.
# What happened to salary, and why?

employee.setdefault(
  'department', "Not Assigned"
)

employee.setdefault(
  'salary', 100000
)

print(employee)
# final output: {'name': 'Amit', 'salary': 70000, 'department': 'Not Assigned'}

# 🧠 Intermediate Challenge — Sales Analysis
# Given:

sales = {
  "January": 50000,
  "February": 120000,
  "March": 75000,
  "April": 150000,
  "May": 90000
}

# Write a program to:

# 1. Print every month and sales amount.
# 2. Calculate total sales.
# 3. Calculate average sales.
# 4. Print only months with sales greater than 100000.
# 5. Create a new dictionary called sales_lakhs where each sales value is converted into lakhs.

# Expected sales_lakhs:

# {
#   "January": 0.5,
#   "February": 1.2,
#   "March": 0.75,
#   "April": 1.5,
#   "May": 0.9
# }

# For step 5, use a dictionary comprehension.

# 1. Print every month and sales amount.

for month, sale in sales.items():
  print(month, sale)

# 2. Calculate total sales.

total_sales = sum(sales.values())
print(total_sales)

# 3. Calculate average sales.

average_monthly_sales = round(sum(sales.values()) / len(sales), 2)
print(average_monthly_sales)

# 4. Print only months with sales greater than 100000.

for month, sale in sales.items():
  if sale > 100000:
    print(month, sale)

# 5. Create a new dictionary called sales_lakhs where each sales value is converted into lakhs.

sales_lakhs = {
  month: sale / 100000
  for month, sale in sales.items()
}

print(sales_lakhs)

# 🎯 Interview-Style Problem
# Consider:

employees = [
  {"name": "Raj", "department": "IT", "salary": 85000},
  {"name": "Priya", "department": "HR", "salary": 75000},
  {"name": "Amit", "department": "IT", "salary": 95000},
  {"name": "Neha", "department": "Finance", "salary": 90000}
]

# This is a list of dictionaries.
# Write code to:
# 1. Print each employee's name.
# 2. Print only employees from "IT".
# 3. Print employees whose salary is greater than 80000.
# 4. Calculate the total salary.
# 5. Calculate the average salary.

# 1. Print each employee's name.

for emp in employees:
    print(emp['name'])

# 2. Print only employees from "IT".

for emp in employees:
    if emp['department'] == 'IT':
        print(emp)

# 3. Print employees whose salary is greater than 80000.

for emp in employees:
    if emp['salary'] > 80000:
        print(emp)

# 4. Calculate the total salary.

total_salary = sum(emp['salary'] for emp in employees)
print('Total Salary:', total_salary)

# 5. Calculate the average salary.

average_salary = sum(emp['salary'] for emp in employees) / len(employees)
print('Average Salary:', average_salary)
