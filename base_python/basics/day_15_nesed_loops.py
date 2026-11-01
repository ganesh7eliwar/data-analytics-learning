# Nested Loops

# Simple Example

for i in range(1, 4):
  for j in range(1, 4):
    print(i, j)

# Nested loops with lists

departments = ["Sales", "Finance", "HR"]
employees = ["Amit", "Priya", "Rahul"]

for department in departments:
  for employee in employees:
    print(department, employee)

# Nested loops and 2D data
# This is particularly important for data analysis.

sales = [
  [100, 200, 300],
  [400, 500, 600],
  [700, 800, 900]
]

for row in sales:
  for value in row:
    print(value)

# Nested loops with if

sales = [
  [50000, 120000, 80000],
  [150000, 90000, 110000]
]

for row in sales:
  for sale in row:
    if sale >= 100000:
      print("Target Achieved:", sale)

# Nested while loops

i = 1

while i <= 3:
  j = 1

  while j <= 3:
    print(i, j)
    j += 1

  i += 1

# Hands-on Practice

# Q1 — Basic nested loop
# Write nested loops that produce:
# 1 1
# 1 2
# 1 3
# 2 1
# 2 2
# 2 3
# 3 1
# 3 2
# 3 3

for i in range(1, 4):
  for j in range(1, 4):
    print(i, j)

# Q2 — Multiplication table
# Use nested loops to print:
# 1 x 1 = 1
# 1 x 2 = 2
# 1 x 3 = 3
# 2 x 1 = 2
# 2 x 2 = 4
# 2 x 3 = 6
# 3 x 1 = 3
# 3 x 2 = 6
# 3 x 3 = 9

for i in range(1, 4):
  for j in range(1, 4):
    print(i, 'x', j, '=', i * j)

# Q3 — Nested list
# Given:

sales = [
    [100, 200, 300],
    [400, 500, 600],
    [700, 800, 900]
]
# Use nested loops to print every sales value.

for row in sales:
  for value in row:
    print(value)

# Q4 — Find target sales
# Given:

sales = [
    [50000, 120000, 80000],
    [150000, 90000, 110000],
    [70000, 95000, 130000]
]
# Use nested loops.
# For every value:
# - If sales >= 100000, print:
# Target Achieved: <value>

for sale in sales:
  for value in sale:
    if value >= 100000:
      print('Target Achieved', value)

# Q5 — Department and employee combinations
# Given:

departments = ["Sales", "Finance", "HR"]
employees = ["Amit", "Priya"]

for department in departments:
  for employee in employees:
    print(department, employee)

# Interview-Style Problem
# Given:

numbers = [2, 4, 6, 8, 10]

# Use nested loops to find all pairs of numbers whose sum equals 12.
# Expected:
# 2 10
# 4 8
# 6 6
# 8 4
# 10 2

for i in numbers:
  for j in numbers:
    if i + j == 12:
      print(i, j)

# Mini Project — Branch Sales Analyzer
# Given:

branch_sales = [
    [50000, 75000, 120000],
    [90000, 110000, 80000],
    [150000, 95000, 125000]
]

# Each inner list represents one branch's monthly sales.
# For every sale:
# - < 100000 → print "Below Target"
# - >= 100000 → print "Target Achieved"
# Also print the actual amount.
# For example:
# Branch 1
# 50000 Below Target
# 75000 Below Target
# 120000 Target Achieved

branch = 1

for sales in branch_sales:

  print('Branch ', branch)

  for sale in sales:
    if sale >= 100000:
      print(sale, 'Target Achieved')
    else:
      print(sale, 'Below Target')

  branch += 1
