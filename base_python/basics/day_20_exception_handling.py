# Exception Handling for Data Analysis
# What Is an Exception?
# An exception is an error that occurs while Python is executing a program.

# Example:

# sales = [100, 200, 300]
# average = sum(sales) / 0

# Python raises: ZeroDivisionError

# Another example:

# salary = int("N/A")

# Python raises: ValueError

# The important idea: An exception interrupts the normal flow of your program unless you handle it.

# Basic try / except
# Syntax:

# try:
  # code that might raise an exception
# except:    
  # what to do if an exception occurs

# Example:

# try:
#   number = int("N/A")
# except:
#   print("Invalid number")

# Output:
# Invalid number
# Instead of the program crashing, the exception is handled.

# Don't Use Bare except When You Know the Exception
# This works:

# try:
#   number = int("N/A")
# except:
#   print("Invalid number")

# But it's generally better to specify the exception:

# try:
#   number = int("N/A")
# except ValueError:
#   print("Invalid number")

# Why?
# Because ValueError tells us what kind of problem we're expecting.
# This is better for debugging and maintenance.

# 🧪 Hands-On Practice
# Q1 — Basic Exception
# What will this code output?

# try:
#   number = int("ABC")
#   print(number)
# except ValueError:
#   print("Invalid number")

# Explain why.

# The code will output "Invalid number" because the string "ABC" cannot be converted to an integer,
# which raises a ValueError that is caught by the except block.

# Q2 — Conversion Function
# Create:

# safe_int(value)

# Requirements:
# - Try to convert value to an integer.
# - If successful, return the integer.
# - If conversion raises ValueError, return None.

# Test:
# safe_int("50000")
# safe_int("N/A")
# safe_int("75000")

# Expected:
# 50000
# None
# 75000

def safe_int(value):

  try:
    number = int(value)
    return number

  except ValueError:
    return None

print(safe_int('50000'))
print(safe_int('N/A'))
print(safe_int('75000'))

# Q3 — Clean Transaction Values
# Given:

transactions = [
  "50000",
  "N/A",
  "75000",
  "invalid",
  "100000"
]

# Create:
# clean_transactions(transactions)
# Use your safe_int() function.

# Return:
# [50000, 75000, 100000]
# Do not print inside the function.

def clean_transactions(transactions):

  cleaned = []

  for txn in transactions:
    result = safe_int(txn)

    if result is not None:
      cleaned.append(result)

  return cleaned

cleaned = clean_transactions(transactions=transactions)
print(cleaned)

# Important lesson
# This is a very important data-processing pattern:
# A helper function should handle the problem and communicate the result through its return value.
# The calling function should use that result rather than trying to handle the same exception again.

# Q4 — Count Invalid Values
# Using the same transaction data, create:

# transaction_quality(transactions)

# Return:
# (valid_transactions, invalid_count)

# Expected:
# Valid Transactions: [50000, 75000, 100000]
# Invalid Count: 2
# Use your reusable safe_int() function.

def transaction_quality(transactions):

  valid_txn = []
  invalid_count = 0

  for txn in transactions:

    result = safe_int(txn)

    if result is not None: # Check if the result is a valid number vs None
      valid_txn.append(result)

    else: # Increment when safe_int returns None
      invalid_count += 1

  return valid_txn, invalid_count

valid_txn, invalid_count = transaction_quality(transactions=transactions)

print(f"Valid Transactions: {valid_txn}")
print(f"Invalid Count: {invalid_count}")

# 🧠 Intermediate Challenge — Sales Data
# Given:

sales = [
  "50000",
  "75000",
  "N/A",
  "-2000",
  "100000",
  "ABC",
  "0"
]

# Create:
# analyze_sales_data(sales)

# The function should:
# 1. Convert valid numeric strings to integers.
# 2. Ignore malformed values such as "N/A" and "ABC".
# 3. Keep only sales greater than 0.
# 4. Count valid sales.
# 5. Calculate total.
# 6. Calculate average.
# 7. Count invalid/malformed values.
# 8. Return:
# (valid_sales, count, total, average, invalid_count)

# Expected:
# Valid Sales: [50000, 75000, 100000]
# Count: 3
# Total: 225000
# Average: 75000.0
# Invalid Count: 2

# Notice the distinction:
# "N/A" / "ABC" → malformed → invalid_count
# "-2000"       → valid number, but business-invalid sale
# "0"           → valid number, but business-invalid sale

# This distinction is very important.
# A value can be:
# 1. technically valid data
# 2. but invalid according to the business rule

def analyze_sales_data(sales):

  valid_sales = []
  invalid_count = 0

  for sale in sales:

    result = safe_int(sale)

    if result is None:

      invalid_count += 1
      continue

    if result > 0:

      valid_sales.append(result)

  count = len(valid_sales)
  total = sum(valid_sales)
  average = total / count

  return valid_sales, count, total, average, invalid_count

valid_sales, count, total, average, invalid_count = analyze_sales_data(sales=sales)

print(f'Valid Sales: {valid_sales}')
print(f'Count: {count}')
print(f'Total: {total}')
print(f'Average: {average}')
print(f'Invalid Count: {invalid_count}')

# 🎯 Interview-Style Problem
# You receive employee salary data as strings:

employees = [
  ("Raj", "IT", "65000"),
  ("Priya", "Finance", "N/A"),
  ("Amit", "IT", "-5000"),
  ("Sneha", "HR", "58000"),
  ("Kiran", "Finance", "72000"),
  ("Neha", "IT", "ABC")
]

# Create:
# analyze_employee_salaries(employees)

# Requirements:
# 1. Convert salary strings to integers.
# 2. If conversion fails, treat the salary as malformed.
# 3. Keep only salaries greater than 0.
# 4. Return:
#    - valid employees
#    - valid employee count
#    - total salary
#    - average salary
#    - malformed salary count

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
# Malformed Salaries: 2

# Important:
# - "-5000" successfully converts to an integer, so it is not malformed.
# - But it fails the business rule salary > 0.
# - "N/A" and "ABC" cannot be converted, so they are malformed.
# This distinction is exactly the kind of thing I want you to be able to explain in an interview.

def analyze_employee_salaries(employees):

  valid_employees = []
  malformed_count = 0
  total = 0

  for name, dept, salary in employees:

    result = safe_int(salary)

    if result is None:

      malformed_count += 1
      continue

    if result > 0:

      total += result
      valid_employees.append((name, dept, result))

  count = len(valid_employees)
  average = total / count

  return valid_employees, count, total, average, malformed_count

valid_employees, count, total, average, malformed_count = analyze_employee_salaries(employees=employees)

print(f'Valid Employees: {valid_employees}')
print(f'Count: {count}')
print(f'Total: {total}')
print(f'Average: {average}')
print(f'Malformed Salaries: {malformed_count}')
