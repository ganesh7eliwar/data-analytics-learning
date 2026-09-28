# List Methods

# Hands-On Practice

# Q1 — Sorting
# Given:

sales = [85000, 120000, 45000, 150000, 95000]

# Sort the list from highest to lowest using sort().

sales.sort(reverse=True)

print(sales)

# Q2 — sort() vs sorted()
# Given:

sales = [50000, 120000, 75000]

# Create:
# sorted_sales

# using sorted() while keeping the original sales unchanged.
# Print both.

sorted_sales = sorted(sales)

print(sales)
print(sorted_sales)

# Q3 — Counting
# Given:

departments = ["IT", "HR", "IT", "Finance", "IT", "HR", "Sales"]

# Find:
# 1. Number of IT employees
# 2. Number of HR employees
# 3. Number of Sales employees
# Use count().

print('Number of IT employees : ', departments.count('IT'))
print('Number of HR employees : ', departments.count('HR'))
print('Number of Sales employees: ', departments.count('Sales'))

# Q4 — Index
# Given:

employees = ["Raj", "Priya", "Amit", "Neha", "Priya"]

# Find the index of the first occurrence of "Priya".
# Then answer: What would index() do if "Rahul" were searched instead?

print('Index of Priya in employees : ', employees.index('Priya'))

# If 'Rahul' would have searched in the employees list then I would have got a valuerror.

# Q5 — Copy
# Predict the output:

sales = [100, 200, 300]

backup = sales.copy()
backup.append(400)

# Output:

# sales = [100, 200, 300]
# backup = [100, 200, 300, 400]

# Q6 — Debugging Interview Question
# What's wrong here?

sales = [50000, 120000, 75000]

# sorted_sales = sales.sort(reverse=True)
# print(sorted_sales)

# Fix it in two different ways:
# 1. Using sort()
# 2. Using sorted()

# Fixed Code:

sales.sort(reverse=True)
sorted_sales = sorted(sales, reverse=True)

print(sales)
print(sorted_sales)

# 🧠 Intermediate Challenge
# Given:

sales = [50000, -10000, 120000, 75000, -5000, 150000, 90000]

# Perform these operations:
# 1. Create a new list containing only positive sales.
# 2. Sort that new list from highest to lowest.
# 3. Find the highest sale.
# 4. Find the lowest valid sale.
# 5. Count how many valid sales are greater than 75000.
# Try to solve this using concepts you've already learned:
# - for
# - if
# - list
# - append()
# - sort()
# - count() or another appropriate approach
# - max()
# - min()

positive_sales = []
high_value_sales = []

for value in sales:

  if value > 0:
    positive_sales.append(value)

positive_sales.sort(reverse=True)

highest_sale = max(positive_sales)
lowest_sale = min(positive_sales)

for sale in positive_sales:

  if sale > 75000:
    high_value_sales.append(sale)

print('Highest Sale: ', highest_sale)
print('Lowest Sale: ', lowest_sale)
print('Count of High value sales: ', len(high_value_sales))

# 🎯 Interview-Style Problem
# You receive employee performance scores:

scores = [72, 85, 90, 72, 65, 90, 88, 72]

# Write Python code to:
# 1. Create a copy of the list.
# 2. Sort the copy from highest to lowest.
# 3. Count how many employees scored 72.
# 4. Find the position of the first 90 in the original list.
# 5. Print both the original and sorted lists.
# Important: The original list should remain in its original order.

scores_copy = scores.copy()

scores_copy.sort(reverse=True)

count_72 = scores.count(72)
index_90 = scores.index(90)

print(count_72)
print(index_90)
print(scores)
print(scores_copy)
