# List Comprehensions

# The Basic Structure

# [expression for item in iterable]

# Example:

numbers = [1, 2, 3, 4, 5]

squares = [number * number for number in numbers]

print(squares)

# Read it like this:
# For every number in numbers, put number * number into the new list.

# Traditional for Loop vs List Comprehension

# Traditional approach:

sales = [50000, 75000, 120000, 150000]

high_sales = []

for sale in sales:
  if sale > 100000:
    high_sales.append(sale)

# List comprehension:

sales = [50000, 75000, 120000, 150000]

high_sales = [sale for sale in sales if sale > 100000]

# Same result: [120000, 150000]
# The comprehension is shorter.

# Transformation with List Comprehension

# A comprehension isn't only for filtering.
# You can transform values.

# Example:

sales = [10000, 20000, 30000]
sales_in_lakhs = [sale / 100000 for sale in sales]

print(sales_in_lakhs)

# Output:
# [0.1, 0.2, 0.3]

# Filtering + Transformation

# This is where list comprehensions become particularly useful.
# Suppose:

sales = [50000, -10000, 120000, 75000, -5000]

# We want:
# Keep only positive sales and convert them to lakhs.

valid_sales_lakhs = [sale / 100000 for sale in sales if sale > 0]

print(valid_sales_lakhs)

# The structure is:
# [transformation for item in collection if condition]

# if...else Inside a List Comprehension

# There's an important syntax difference when you want to produce different values.
# Suppose:

sales = [50000, 120000, 75000]

# We want:
# - sales >= 100000 → "High"
# - otherwise → "Normal"

# You could write:

categories = []

for sale in sales:
  if sale >= 100000:
    categories.append("High")
  else:
    categories.append("Normal")

# List comprehension:

categories = [
  "High" if sale >= 100000 else "Normal"
  for sale in sales
]

print(categories)

# Important syntax

# Filtering:

# [expression for item in items if condition]

# Conditional transformation:

# [value_if_true if condition else value_if_false for item in items]

# These look similar but work differently.

# Data Analyst Example — Data Cleaning

# Suppose you have:

names = [" Raj ", " Priya", "Amit ", " Neha "]

# You want to remove unnecessary spaces.

clean_names = [name.strip() for name in names]

print(clean_names)

# Output:
# ['Raj', 'Priya', 'Amit', 'Neha']

# This is a very realistic data-cleaning pattern.

# Another example:

emails = ["A@GMAIL.COM", "B@GMAIL.COM", "C@GMAIL.COM"]
clean_emails = [email.lower() for email in emails]

print(clean_emails)

# Result: ['a@gmail.com', 'b@gmail.com', 'c@gmail.com']

# List Comprehension with Strings
# Given:

names = ["Raj", "Priya", "Amit", "Neha"]

# Get name lengths:

name_lengths = [len(name) for name in names]

print(name_lengths)

# Output:
# [3, 5, 4, 4]

# This is a simple example of applying a function to every item.

# Nested List Comprehensions

# You may encounter this:

matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

flattened = [value for row in matrix for value in row]

print(flattened)

# Output:
# [1, 2, 3, 4, 5, 6]

# Read it carefully:

# for row in matrix
#   for value in row

# This is equivalent to:

flattened = []

for row in matrix:
  for value in row:
    flattened.append(value)

# Practical Data Analysis Example

# Given:

transactions = [50000, 120000, -5000, 75000, 200000, -10000]

# Valid transactions

valid_transactions = [
  transaction
  for transaction in transactions
  if transaction > 0
]

# Convert to lakhs

transactions_lakhs = [
  transaction / 100000
    for transaction in transactions
    if transaction > 0
]

# Categorize transactions

categories = [
  "High" if transaction >= 100000 else "Normal"
    for transaction in transactions
    if transaction > 0
]

# Notice that the third example both filters and transforms.

# 🧪 Hands-On Practice

# Given:

numbers = [1, 2, 3, 4, 5]

# Create: squares
# containing the square of every number.

squares = [number * number for number in numbers]

print(squares)

# Q2 — Filtering
# Given:

numbers = [10, 25, 30, 45, 50, 60]

# Create:
# large_numbers
# containing only numbers greater than 30.

large_numbers = [number for number in numbers if number > 30]

print(large_numbers)

# Q3 — Filtering + transformation
# Given:

sales = [50000, -10000, 120000, 75000, -5000, 150000]

# Create: sales_lakhs
# containing only positive sales converted into lakhs.

sales_lakhs = [sale / 100000 for sale in sales if sale > 0]

print(sales_lakhs)

# Q4 — Conditional transformation
# Given:

sales = [50000, 120000, 75000, 150000]

# Create: categories
# Rules:
# - >= 100000 → "High"
# - otherwise → "Normal"

categories = [
  'High' if sale >= 100000 else 'Normal'
  for sale in sales
]

print(categories)

# Q5 — Data cleaning
# Given:

names = [" Raj ", " Priya", "Amit ", " Neha "]

# Create a new list called: clean_names
# where leading/trailing spaces are removed.

clean_names = [name.strip() for name in names]

print(clean_names)

# Q6 — Interview-style
# Given:

scores = [45, 67, 82, 91, 55, 76, 88]

# Create: passed_scores
# containing scores >= 60.

# Then create: passed_scores_doubled
# containing each passing score multiplied by 2.

passed_scores = [score for score in scores if score >= 60]
passed_scores_doubled = [score * 2 for score in passed_scores]

print(passed_scores)
print(passed_scores_doubled)

# 🧠 Intermediate Challenge
# Given:

sales = [50000, -10000, 120000, 75000, -5000, 150000, 90000]

# Create one list comprehension that produces the positive sales in lakhs.
# Then create another list comprehension that categorizes only positive sales:
# - >= 100000 → "High"
# - < 100000 → "Normal"

# Expected: [0.5, 1.2, 0.75, 1.5, 0.9]
# and: ['Normal', 'High', 'Normal', 'High', 'Normal']

sales_in_lakhs = [
  sale / 100000
  for sale in sales
  if sale > 0
]

sales_category = [
  'High' if sale >= 100000 else 'Normal'
  for sale in sales
  if sale > 0
]

print(sales_in_lakhs)
print(sales_category)

# 🎯 Interview Challenge
# You receive customer names:

customers = [
  " raj ",
  "PRIYA",
  " Amit ",
  "neha",
  " RAHUL "
]

# Create a cleaned list where:
# 1. Leading/trailing spaces are removed.
# 2. Names are converted to proper title case.
# Expected: ['Raj', 'Priya', 'Amit', 'Neha', 'Rahul']
# Constraint: Use a list comprehension.

cleaned_customers = [
  customer.strip().title()
  for customer in customers
]

print(cleaned_customers)

# ⭐ Key Interview Concepts to Lock In:
# You should now be able to recognize these three patterns immediately.

# 1. Transformation

[x * 2 for x in numbers]

# Take every item and transform it.

# 2. Filtering

[x for x in numbers if x > 10]

# Keep only items satisfying a condition.

# 3. Conditional transformation

["High" if x >= 100 else "Normal" for x in numbers]

# Produce different output depending on a condition.
