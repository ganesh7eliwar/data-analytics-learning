# enumerate() and zip()

# Part 1 — enumerate()

# enumerate() syntax

# enumerate(iterable, start=0)

# Suppose you have:

employees = ["Amit", "Priya", "Rahul"]

# If you want both the position and the employee name, a beginner might write:

# index = 0

# for employee in employees:
#   print(index, employee)
#   index += 1

# This works, but Python gives us a cleaner solution:

for index, employee in enumerate(employees):
    print(index, employee)

# Starting enumerate() at 1

# Sometimes users want human-friendly numbering.
# You can specify start:

for number, employee in enumerate(employees, start=1):
  print(number, employee)

# enumerate() with conditions

sales = [50000, 120000, 75000, 150000]

for index, sale in enumerate(sales, start=1):
  if sale >= 100000:
    print("Month", index, "Target Achieved")

# Data Analyst example

departments = ["Sales", "Finance", "HR", "IT"]

# If we want numbered departments:

for number, department in enumerate(departments, start=1):
  print(number, department)

# Part 2 — zip()

# Suppose we have two lists:

employees = ["Amit", "Priya", "Rahul"]
salaries = [50000, 60000, 75000]

# We want:
# Amit 50000
# Priya 60000
# Rahul 75000

# A beginner might use indexes:

for i in range(len(employees)):
  print(employees[i], salaries[i])

# But Python gives us a cleaner approach:

for employee, salary in zip(employees, salaries):
  print(employee, salary)

# zip() with three lists

employees = ["Amit", "Priya", "Rahul"]
departments = ["Sales", "Finance", "HR"]
salaries = [50000, 60000, 75000]

for employee, department, salary in zip(employees, departments, salaries):
    print(employee, department, salary)

# enumerate() + zip()

employees = ["Amit", "Priya", "Rahul"]
salaries = [50000, 60000, 75000]

for index, (employee, salary) in enumerate(zip(employees, salaries), start=1):
    print(index, employee, salary)

# Hands-on Practice

# Q1 — enumerate()
# Given:

employees = ["Amit", "Priya", "Rahul", "Neha"]

# Use enumerate() to print:
# 1 Amit
# 2 Priya
# 3 Rahul
# 4 Neha

for index, employee in enumerate(employees, start=1):
  print(index, employee)

# Q2 — Sales index
# Given:

sales = [50000, 120000, 75000, 150000]

# Use enumerate() starting at 1.
# Print only the months where sales are at least 100000.

# Expected:
# Month 2 Target Achieved 120000
# Month 4 Target Achieved 150000

for index, sale in enumerate(sales, start=1):
  if sale >= 100000:
    print('Month', index, 'Target Achieved', sale)

# Q3 — zip()
# Given:

employees = ["Amit", "Priya", "Rahul"]
salaries = [50000, 60000, 75000]

for employee, salary in zip(employees, salaries):
  print(employee, salary)

# Q4 — zip() + condition
# Given:

employees = ["Amit", "Priya", "Rahul", "Neha"]
salaries = [50000, 80000, 120000, 95000]

# Use zip().

# Print:
# - salary < 100000 → "Below Target"
# - salary >= 100000 → "Target Achieved"

# Expected:
# Amit Below Target
# Priya Below Target
# Rahul Target Achieved
# Neha Below Target

for employee, salary in zip(employees, salaries):

  if salary >= 100000:
    print(employee, 'Target Achieved')
  else:
    print(employee, 'Below Target')

# Intermediate

# Q5 — enumerate() + zip()
# Given:

employees = ["Amit", "Priya", "Rahul"]
departments = ["Sales", "Finance", "HR"]
salaries = [50000, 60000, 75000]

# Use:
# enumerate() and: zip()

# to produce:
# 1 Amit Sales 50000
# 2 Priya Finance 60000
# 3 Rahul HR 75000

for index, (employee, department, salary) in enumerate(zip(employees, departments, salaries)):
  print(index, employee, department, salary)

# Interview-Style Problem
# Given:

employees = ["Amit", "Priya", "Rahul", "Neha"]
sales = [85000, 120000, 95000, 150000]

# Use enumerate() + zip().

# Print:
# Employee 1: Amit - Below Target
# Employee 2: Priya - Target Achieved
# Employee 3: Rahul - Below Target
# Employee 4: Neha - Target Achieved
# The target is 100000.

for index, (employee, sale) in enumerate(zip(employees, sales), start=1):

  if sale >= 100000:
    print('Employee', index,':', employee, '- Target Achieved')
  else:
    print('Employee', index,':', employee, '- Below Achieved')

# Mini Project — Employee Performance Report
# Given:

employees = ["Amit", "Priya", "Rahul", "Neha"]
departments = ["Sales", "Finance", "HR", "IT"]
scores = [85, 92, 68, 76]

# Build a report using enumerate() + zip().

# Rules:
# - >= 90 → Outstanding
# - >= 75 → Excellent
# - >= 60 → Good
# - < 60 → Needs Improvement

# Expected structure:
# 1 Amit Sales 85 Excellent
# 2 Priya Finance 92 Outstanding
# 3 Rahul HR 68 Good
# 4 Neha IT 76 Excellent

for index, (employee, department, score) in enumerate(zip(employees, departments, scores), start=1):

  if score >= 90:
    print(index, employee, department, score, 'Outstanding')
  elif score >= 75:
    print(index, employee, department, score, 'Excellent')
  elif score >= 60:
    print(index, employee, department, score, 'Good')
  else:
    print(index, employee, department, score, 'Needs Improvement')
