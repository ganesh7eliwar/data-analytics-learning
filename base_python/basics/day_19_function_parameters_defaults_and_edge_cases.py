# Function Parameters, Defaults & Edge Cases

# 🧪 Hands-On Practice
# Q1 — Positional vs Keyword Arguments
# Given:

def employee_info(name, department, salary):
  return name, department, salary

# Write three different valid calls:
# 1. All positional arguments 
# 2. All keyword arguments
# 3. One positional + remaining keyword arguments
# Then explain the difference.

# 1. All positional arguments
employee_info("Raj", "IT", 65000)

# 2. All keyword arguments
employee_info(name="Raj", department="IT", salary=65000)

# 3. One positional + remaining keyword arguments
employee_info("Raj", department="IT", salary=65000)

# the difference between these calls is in how the arguments are passed to the function.
# - In the first call, all arguments are passed in the order they are defined in the function.
# - In the second call, all arguments are passed using their parameter names, allowing for flexibility in the order of arguments.
# - In the third call, the first argument is passed positionally, while the remaining arguments are passed using their parameter names,
# allowing for a mix of both styles. This can be useful when you want to specify certain arguments explicitly while still maintaining the order for others.

# Q2 — Default Parameter
# Create:
# get_high_sales(sales, threshold=100000)
# Return all sales greater than or equal to the threshold.
# Given:

sales = [50000, 100000, 125000, 150000]

# Test:
# get_high_sales(sales)

# and:
# get_high_sales(sales, 120000)

# Expected:
# [100000, 125000, 150000]
# [125000, 150000]

# Pay attention to the >= boundary.

def get_high_sales(sales, threshold=100000):

  high_sales = []

  for sale in sales:
    if sale >= threshold:
      high_sales.append(sale)

  return high_sales

print(get_high_sales(sales=sales))
print(get_high_sales(sales, 120000))

# Q3 — Empty Data
# Create:

# calculate_average(sales)

# Requirements:
# - If sales is empty, return None.
# - Otherwise return the average.

# Test:
# calculate_average([])
# calculate_average([100, 200, 300])

# Expected:
# None
# 200.0

def calculate_average(sales):

  if not sales:
    return None

  return sum(sales) / len(sales)

print(calculate_average([]))
print(calculate_average([100, 200, 300]))

# Q4 — Handle None
# Create:
# calculate_total(sales)
# Given:

sales = [50000, None, 75000, None, 100000]

# Ignore None values and return:
# 225000

def calculate_total(sales):

  total_sales = 0

  for sale in sales:
    if sale is not None:
      total_sales += sale

  return total_sales

print(calculate_total(sales))

# Q5 — Validation Function
# Create:

# is_valid_transaction(amount)

# A valid transaction must:
# 1. Not be None
# 2. Be greater than 0

# Test:
# 50000
# None
# -2000
# 0
# 75000

# Expected:
# True
# False
# False
# False
# True

def is_valid_transaction(amount):
  return amount is not None and amount > 0

print(is_valid_transaction(50000))
print(is_valid_transaction(None))
print(is_valid_transaction(-2000))
print(is_valid_transaction(0))
print(is_valid_transaction(75000))

# Q6 — Combine Functions
# Given:

transactions = [50000, None, -2000, 75000, 0, 100000]

# Create:
# get_valid_transactions(transactions)

# Use your is_valid_transaction() function.
# Expected:
# [50000, 75000, 100000]

def get_valid_transactions(transactions):

  valid_transactions = []

  for txn in transactions:
    if is_valid_transaction(txn):
      valid_transactions.append(txn)

  return valid_transactions

valid_transactions = get_valid_transactions(transactions=transactions)
print(valid_transactions)

# 🧠 Intermediate Challenge — Transaction Summary
# Create:

# transaction_summary(transactions)

# Given:

transactions = [
  50000,
  None,
  -2000,
  75000,
  0,
  100000,
  None
]

# The function should:
# 1. Keep only valid transactions.
# 2. Calculate valid transaction count.
# 3. Calculate total.
# 4. Calculate average.
# 5. Return: (valid_transactions, count, total, average)

# Expected:
# Valid Transactions: [50000, 75000, 100000]
# Count: 3
# Total: 225000
# Average: 75000.0

# Use your reusable functions wherever appropriate.

def transaction_summary(transactions):

  valid_transactions = get_valid_transactions(transactions=transactions)
  count = len(valid_transactions)
  total = sum(valid_transactions)
  average = total / count

  return valid_transactions, count, total, average

valid_transactions, count, total, average = transaction_summary(transactions=transactions)

print(f'Valid Transactions: {valid_transactions}')
print(f'Count: {count}')
print(f'Total: {total}')
print(f'Average: {average}')

# 🎯 Interview-Style Problem
# You receive employee salary data:

employees = [
  ("Raj", "IT", 65000),
  ("Priya", "Finance", None),
  ("Amit", "IT", -5000),
  ("Sneha", "HR", 58000),
  ("Kiran", "Finance", 72000),
  ("Neha", "IT", 0)
]

# Create:
# analyze_salaries(employees)

# The function should:
# 1. Keep only employees whose salary is not None and greater than 0.
# 2. Return:
#    - valid employee records
#    - employee count
#    - total salary
#    - average salary

# Expected valid employees:
# [
#     ("Raj", "IT", 65000),
#     ("Sneha", "HR", 58000),
#     ("Kiran", "Finance", 72000)
# ]

# Expected:
# Count: 3
# Total: 195000
# Average: 65000.0

# Important: Do not print inside the function. Return the results and print them outside.

def analyze_salaries(employees):

  valid_employees = []
  total = 0

  for employee in employees:
    name, department, salary = employee

    if salary is not None and salary > 0:
      valid_employees.append((name, department, salary))
      total += salary

  count = len(valid_employees)
  average = total / count

  return valid_employees, count, total, average

valid_employees, count, total, average = analyze_salaries(employees=employees)

print(f'Expected Valid Employees: {valid_employees}')
print(f'Count: {count}')
print(f'Total: {total}')
print(f'Average: {average}')
