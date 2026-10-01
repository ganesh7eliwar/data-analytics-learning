# Functions Fundamentals

# Function Syntax
# Basic syntax:

# def function_name():
  # function body
  # statement

# Example:

# def greet():
#   print("Hello, Python")

# greet()  # Calling the function

# Multiple Parameters
# A function can have multiple parameters.

# def calculate_total(price, quantity):
#   total = price * quantity
#   print(total)

# Call:

# calculate_total(500, 3)

# Output:
# 1500
# Here:
# price     → 500
# quantity  → 3

# Default Parameters
# You can provide a default value.

# def greet1(name, country='India'):
#   print(f'Hey, there I am {name}, from {country}')

# greet1("Raj")

# Why Default Parameters Are Useful
# Imagine:

# def calculate_discount(price, discount=10):
#   final_price = price - (price * discount / 100)
#   return final_price

# You can use the default:

# print(calculate_discount(1000)) # Output: 900.0

# Multiple Values Can Be Returned
# Python allows:

# def calculate_sales(sales):
#   total = sum(sales)
#   average = total / len(sales)
  
#   return total, average

# total_sales, average_sales = calculate_sales(
#   [50000, 75000, 100000]
# )

# print(total_sales)
# print(average_sales)

# (total, average)

# 🧪 Hands-On Practice
# Q1 — Basic Function
# Create a function:

# greet()

# that prints:
# Hello, Python
# Call the function three times.

def greet():
  print('Hello, Python')

greet()
greet()
greet()

# Q2 — Function with Parameter
# Create:

# greet1(name)

# It should print: Hello Raj
# when called with:
# greet("Raj")
# Test it with at least three different names.

def greet(name):
  print(f'Hello {name}')

greet('Maggie')
greet('Rosita')
greet('Tara')

# Q3 — Two Parameters
# Create:
# calculate_total(price, quantity)
# It should calculate and return:
# price × quantity
# Test: calculate_total(500, 3)
# Expected:
# 1500

def calculate_total(price, quantity):
  total = price * quantity
  return total

result = calculate_total(500, 3)
print(result)

# Q4 — Default Parameter
# Create:
# calculate_discount(price, discount=10)
# Return the final price after applying the discount.
# Test: calculate_discount(1000), calculate_discount(1000, 20)
# Expected:
# 900
# 800

def calculate_discount(price, discount=10):
  final_price = price - (price * discount / 100)
  return final_price

print(calculate_discount(1000))
print(calculate_discount(1000, 20))

# Q5 — print() vs return
# Create two functions:
# Function A
# add_print(a, b)
# which prints the result.
# Function B
# add_return(a, b)
# which returns the result.
# Then:
# result_a = add_print(10, 20)
# result_b = add_return(10, 20)
# print(result_a)
# print(result_b)
# Predict the output before running it.

def function_a_print(a, b):
  add = a + b
  print(add)

def function_b_return(a, b):
  add = a + b
  return add

result_a = function_a_print(10, 20) # Prints 30 to console, result_a becomes None
result_b = function_b_return(10, 20) # No console output, result_b becomes 30

print(result_a) # Prints None
print(result_b) # Prints 30

# Q6 — Sales Function
# Create: calculate_total_sales(sales)
# Given:

sales = [50000, 75000, 90000]

# return the total sales.
# Expected:
# 215000

def calculate_total_sales(sales):
  total_sales = sum(sales)
  return total_sales

total_sales = calculate_total_sales(sales)
print(total_sales)

# Q7 — Valid Sales Function
# Create:
# get_valid_sales(sales)
# Given:

sales = [50000, -2000, 75000, 0, 100000]

# Return only sales greater than 0.
# Expected: [50000, 75000, 100000]

def get_valid_sales(sales):

  valid_sales = []

  for sale in sales:
    if sale > 0:
      valid_sales.append(sale)

  return valid_sales

valid_sales = get_valid_sales(sales)
print(valid_sales)

# 🧠 Intermediate Challenge — Sales Summary Function
# Create:
# sales_summary(sales)
# Given:

sales = [50000, -2000, 75000, 0, 100000]

# The function should:
# 1. Keep only sales greater than 0.
# 2. Calculate the count of valid sales.
# 3. Calculate total valid sales.
# 4. Calculate average valid sales.
# 5. Return all three values.
# Expected:
# Valid Count: 3
# Total: 225000
# Average: 75000
# You should use tuple unpacking when receiving the returned values:
# count, total, average = sales_summary(sales)

def sales_summary(sales):

  valid_count = 0
  total = 0

  for sale in sales:
    if sale > 0:
      valid_count += 1
      total += sale

  average = round(total / valid_count)
  return valid_count, total, average

count, total, average = sales_summary(sales)

print(f'Valid Count: {count}')
print(f'Total: {total}')
print(f'Average: {average}')

# final_summery = f'Valid Count: {count} | Total Sales: {total} | Average: {average}'
# print(final_summery)

# 🎯 Interview-Style Problem
# Create:
# analyze_transactions(transactions)
# Given:

transactions = [
  50000,
  -2000,
  75000,
  0,
  120000,
  -500,
  90000
]

# The function should:
# 1. Identify valid transactions (> 0)
# 2. Count valid transactions
# 3. Calculate total valid transaction amount
# 4. Calculate average valid transaction amount
# 5. Return: (valid_transactions, count, total, average)

# Then unpack the result: valid_transactions, count, total, average = analyze_transactions(transactions)

# Expected:
# Valid Transactions: [50000, 75000, 120000, 90000]
# Count: 4
# Total: 335000
# Average: 83750

# Important:
# Do not print these values from inside the function.
# The function should return them.
# Then the calling code should print them.
# This is specifically testing whether you've understood:
# return vs print()

def analyze_transactions(transactions):

  valid_txn = []
  valid_txn_total = 0

  for txn in transactions:
    if txn > 0:
      valid_txn.append(txn)
      valid_txn_total += txn

  valid_txn_count = len(valid_txn)
  valid_txn_average = valid_txn_total / valid_txn_count
  return valid_txn, valid_txn_count, valid_txn_total, valid_txn_average

valid_transactions, count, total, average = analyze_transactions(transactions)

print(f'Valid Transactions: {valid_transactions}')
print(f'Count: {count}')
print(f'Total: {total}')
print(f'Average: {average}')

# final_summary = f'Valid Transactions: {valid_transactions} | Count: {count} | Total: {total} | Average: {average}'
# print(final_summary)
