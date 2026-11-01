# Function Scope + Reusable Data-Cleaning Functions

# 🧪 Hands-On Practice
# Q1 — Local Scope
# What will this program print?

name = "Raj"

def show_name():

  name = "Priya"
  print(name)

show_name() # prints Priya because of local scope
print(name) # prints Raj because of global scope

# Give the exact output and explain why.

# Q2 — Reusable Cleaning Function
# Create:

# clean_department(department)

# It should:
# 1. Remove leading/trailing spaces.
# 2. Convert the department to uppercase.
# 3. Return the cleaned value.

# Test:
#     "  finance "
#     " IT"
#     "  sales  "

# Expected:
# FINANCE
# IT
# SALES

def clean_department(department):
  return department.strip().upper()

print(clean_department("  finance "))
print(clean_department(" IT"))
print(clean_department("  sales  "))

# Q3 — Validation Function
# Create:

# is_valid_salary(salary)

# A salary is valid if it is greater than 0.
# It should return True or False.

# Test:
# 50000
# 0
# -1000
# 75000

# Expected:
# True
# False
# False
# True

def is_valid_salary(salary):
  return salary > 0

print(is_valid_salary(50000))
print(is_valid_salary(0))
print(is_valid_salary(-1000))
print(is_valid_salary(75000))

# Q4 — Reusable Sales Cleaning
# Given:

sales = [50000, -2000, 75000, 0, 100000, -500]

# Create:
# get_valid_sales(sales)

# But this time, use your is_valid_sale() function from the lesson.
# Expected:
# [50000, 75000, 100000]

def is_valid_sale(sale):
  return sale > 0

def get_valid_sales(sales):

  valid_sales = []

  for sale in sales:
    if is_valid_sale(sale):
      valid_sales.append(sale)

  return valid_sales

sales = get_valid_sales(sales)
print(sales)

# Q5 — Function Combination
# Create these two functions:

# calculate_total(sales)
# calculate_average(sales)

# Both must return their results.

# Then:

# sales = [50000, 75000, 100000]
# total = calculate_total(sales)
# average = calculate_average(sales)
# print(total)
# print(average)

# Expected:
# 225000
# 75000

def calculate_total(sales):

  total = sum(sales)
  return total

total = calculate_total(sales)

def calculate_average(sales):

  average = calculate_total(sales) / len(sales)
  return average

average = calculate_average(sales)

print(total)
print(average)

# Q6 — Data Cleaning
# Given:

departments = [
  " finance ",
  "IT",
  "sales",
  "HR  ",
  " finance"
]

# Create a function:

# clean_departments(departments)

# It should return: ['FINANCE', 'IT', 'SALES', 'HR', 'FINANCE']
# Use your clean_department() function inside it.

def clean_departments(departments):

  clean_dept_list = []

  for department in departments:
    cleaned_dept = clean_department(department)
    clean_dept_list.append(cleaned_dept)

  return clean_dept_list

cleaned_dept = clean_departments(departments)
print(cleaned_dept)

# 🧠 Intermediate Challenge
# Create:
# sales_report(sales)
# Given:

sales = [50000, -2000, 75000, 0, 100000, -500]

# The function should:
# 1. Get valid sales using your reusable validation function.
# 2. Calculate count.
# 3. Calculate total.
# 4. Calculate average.
# 5. Return:
# (valid_sales, count, total, average)

# Expected:
# Valid Sales: [50000, 75000, 100000]
# Count: 3
# Total: 225000
# Average: 75000

# Then unpack:
# valid_sales, count, total, average = sales_report(sales)

# Do not print from inside sales_report().

def sales_report(sales):

  valid_sales = get_valid_sales(sales)
  count = len(valid_sales)
  total = calculate_total(valid_sales)
  average = calculate_average(valid_sales)

  return valid_sales, count, total, average

valid_sales, count, total, average = sales_report(sales)

print(f'Valid Sales: {valid_sales}')
print(f'Count: {count}')
print(f'Total: {total}')
print(f'Average: {average}')

# 🎯 Interview-Style Problem
# Given:

employees = [
  ("Raj", " IT ", 65000),
  ("Priya", "Finance", 72000),
  ("Amit", " IT", -5000),
  ("Sneha", " HR ", 58000),
  ("Kiran", "Finance", 0)
]

# Create:

# analyze_employees(employees)

# The function should:
# 1. Clean each department using a reusable function.
# 2. Keep only employees whose salary is greater than 0.
# 3. Return:

  #  - valid employee records
  #  - valid employee count
  #  - total valid salary
  #  - average valid salary

# Expected valid records should have cleaned departments:

# [
#     ("Raj", "IT", 65000),
#     ("Priya", "FINANCE", 72000),
#     ("Sneha", "HR", 58000)
# ]

# Expected:
# Count: 3
# Total: 195000
# Average: 65000

# This one is particularly important because it combines:
# tuples + loops + conditions + functions + string cleaning + validation + aggregation + return values.

def analyze_employees(employees):

  valid_records = []
  total = 0

  def is_valid_salary(salary):
    return salary > 0

  for employee in employees:

    name, department, salary = employee
    clean_dept = clean_department(department)

    if is_valid_salary(salary):

      valid_records.append((name, clean_dept, salary))
      total += salary

  count = len(valid_records)
  average = total / count

  return valid_records, count, total, average

valid_records, count, total, average = analyze_employees(employees=employees)

print(f'Valid Records: {valid_records}')
print(f'Count: {count}')
print(f'Total: {total}')
print(f'Average: {average}')
