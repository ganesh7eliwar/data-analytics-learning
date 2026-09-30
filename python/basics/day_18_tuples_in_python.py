# Tuples in Python

# Basic Example:

employee = ("Raj", 28, "IT", 65000)

print(employee)

# Creating Tuples

numbers = (10, 20, 30, 40)
digits = 10, 20, 30, 40

print(type(numbers))
print(type(digits))

# ⚠️ The Single-Element Tuple Trap
# This is not a tuple:

value = (10) # int

print(type(value))

# To create a one-element tuple:

value = (10,) # tuple

print(type(value))

# Tuple Indexing

# Tuples support indexing just like lists.

employee = ("Raj", 28, "IT", 65000)

print(employee[0])
print(employee[2])
print(employee[-1])

# Output:
# Raj
# IT
# 65000

# Tuple Slicing
# Tuples also support slicing.

numbers = (10, 20, 30, 40, 50)

print(numbers[1:4])

# Output:
# (20, 30, 40)
# And:

print(numbers[::-1])

# Output:
# (50, 40, 30, 20, 10)
# Same slicing rules as lists.

# 🚨 Tuples Are Immutable
# This is the biggest concept.

# With a list:

numbers = [10, 20, 30]
numbers[0] = 100

print(numbers)

# # Output:
# [100, 20, 30]
# But:

numbers = (10, 20, 30)

# numbers[0] = 100

# raises:
# TypeError

# because tuples cannot be modified after creation.
# You cannot do:

# numbers.append(40)

# or:

# numbers.remove(20)

# or:

# numbers[0] = 100

# These operations attempt to modify the tuple.

# 🧪 Hands-On Practice
# Q1 — Create a Tuple
# Create:

employee = ("Raj", 28, "IT", 65000)

# Then print:
# 1. Employee name
# 2. Department
# 3. Salary
# Use indexing.

employee_name = employee[0]
department = employee[2]
salary = employee[-1]

print(employee_name)
print(department)
print(salary)

# Q2 — Tuple Immutability
# Given:

numbers = (10, 20, 30)

# Try:

# numbers[0] = 100

# What happens?
# Explain why.

# print(numbers)

# Output: It raises TypeError because tuples dose not support item assignment.

# Q3 — Single-Element Tuple
# Create:
# 1. An integer containing 10
# 2. A tuple containing 10
# Then print their types.

int_type = (10)
tuple_type = (10,)

print('My Type is:', type(int_type))
print('My Type is:', type(tuple_type))

# Q4 — Tuple Slicing
# Given:

numbers = (10, 20, 30, 40, 50)

# Print:
# 1. (20, 30, 40)
# 2. (10, 30, 50) using slicing with a step
# 3. The tuple in reverse order

print(numbers[1:4])
print(numbers[::2])
print(numbers[::-1])

# Q5 — Tuple Unpacking
# Given:

employee = ("Priya", 30, "Finance")

# Unpack into:
# name
# age
# department
# Then print all three.

name, age, department = employee

print(name)
print(age)
print(department)

# Q6 — zip() + Tuple Unpacking
# Given:

names = ["Raj", "Priya", "Amit"]
salaries = [65000, 72000, 58000]

# Use:
# zip()
# to print:
# Raj 65000
# Priya 72000
# Amit 58000
# Do not manually use indexes.

for name, salary in zip(names, salaries):
  print(name, salary)

# Q7 — Tuple Methods
# Given:

scores = (80, 90, 75, 90, 85, 90)

# Find:
# 1. How many times 90 occurs
# 2. The first index of 90
# Use tuple methods.

count_of_90 = scores.count(90)
position_of_90 = scores.index(90)

print(count_of_90)
print(position_of_90)

# 🧠 Intermediate Challenge — Sales Record
# Given:

sales_record = ("West", 1250000, 42, 29761)

# The fields represent:
# Region
# Total Sales
# Number of Orders
# Average Order Value

# Unpack the tuple and print:
# Region: West
# Total Sales: 1250000
# Orders: 42
# Average Order Value: 29761

# Then answer:
# Why might a tuple be appropriate for representing this fixed record instead of a list?

region, total_sales, number_of_orders, average_order_value =sales_record

print('Region:', region)
print('Total Sales:', total_sales)
print('Orders:', number_of_orders)
print('Average Order Value:', average_order_value)

# 🎯 Interview-Style Problem
# Consider:
employees = [
  ("Raj", "IT", 65000),
  ("Priya", "Finance", 72000),
  ("Amit", "IT", 58000),
  ("Neha", "HR", 61000)
]

# Write Python code to:
# 1. Print every employee's name and salary.
# 2. Print employees whose salary is greater than 60000.
# 3. Calculate total salary of all employees.
# 4. Calculate average salary.
# 5. Print only employees from "IT".
# Use tuple unpacking inside the loop.

# 1. Print every employee's name and salary.

for employee in employees:

  name, department, salary = employee

  print(name, salary)

# 2. Print employees whose salary is greater than 60000.

for employee in employees:

  name, department, salary = employee

  if salary > 60000:
    print(employee)

# 3. Calculate total salary of all employees.

total_salary = 0

for employee in employees:

  name, department, salary = employee

  total_salary += salary

print('Total Employee Salary:', total_salary)

# 4. Calculate average salary.

average_salary = round(total_salary / len(employees), 2)

print(average_salary)

# 5. Print only employees from "IT".

for employee in employees:

  name, department, salary = employee

  if department == 'IT':
    print(employee)
