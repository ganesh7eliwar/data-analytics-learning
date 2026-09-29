# Sets Fundamentals

# 🧪 Hands-On Practice
# Q1 — Create a Set
# Given:

numbers = [10, 20, 10, 30, 20, 40, 50]

# Create:
# unique_numbers
# using set().
# Print it.
# Then print the number of unique values.

unique_numbers = set(numbers)

print(unique_numbers)
print('Number of Unique Values:', len(unique_numbers))

# Q2 — Membership
# Given:

employees = {"Raj", "Priya", "Amit", "Neha"}

# Check whether:
# 1. "Raj" exists
# 2. "Rahul" exists
# Use in.

print('Raj' in employees)
print('Rahul' in employees)

# Q4 — remove() vs discard()
# Given:

departments = {"IT", "HR", "Finance"}

# Try:

# departments.remove("Sales")

# What happens?
# Then create the set again and try:

departments.discard("Sales")

# What happens?
# Explain the difference.

# Output: .remove() returned a KeyError whereas, .discard() did nothing.

# Q5 — Union
# Given:

team_a = {"Raj", "Priya", "Amit"}
team_b = {"Priya", "Neha", "Rahul"}

# Find all unique employees across both teams.
# Use: union

unique_employees = team_a | team_b
print(unique_employees)

# Q6 — Intersection
# Using the same sets, find employees who belong to both teams.
# Expected: Priya

common_employees = team_a.intersection(team_b)
print(common_employees)

# Q7 — Difference
# Using:

team_a = {"Raj", "Priya", "Amit"}
team_b = {"Priya", "Neha", "Rahul"}

# Find:
# 1. Employees only in Team A
# 2. Employees only in Team B

emp_only_in_team_a = team_a - team_b
emp_only_in_team_b = team_b - team_a

print(emp_only_in_team_a)
print(emp_only_in_team_b)

# 🧠 Intermediate Challenge — Customer Data Quality
# Yesterday:

yesterday_customers = {
  101,
  102,
  103,
  104,
  105
}

# Today:

today_customers = {
  103,
  104,
  105,
  106,
  107,
  108
}

# Calculate:
# 1. Customers present on both days.
# 2. New customers today.
# 3. Customers present yesterday but not today.
# 4. Total unique customers across both days.
# Then print the results.
# Think carefully about which set operation corresponds to each business question.

# 1. Customers present on both days.

across_days = yesterday_customers.intersection(today_customers)
print(across_days)

# 2. New customers today.

new_customers = today_customers - yesterday_customers
print(new_customers)

# 3. Customers present yesterday but not today.

previous_customers = yesterday_customers - today_customers
print(previous_customers)

# 4. Total unique customers across both days.

total_unique_customers = len(yesterday_customers.union(today_customers))
print(total_unique_customers)

# 🎯 Interview-Style Problem
# You have two product datasets:

warehouse_products = {
  "Laptop",
  "Mouse",
  "Keyboard",
  "Monitor",
  "Printer"
}

sales_products = {
  "Laptop",
  "Mouse",
  "Monitor",
  "Headphones"
}

# Answer:
# 1. Which products exist in both datasets?
# 2. Which products exist in the warehouse but have no sales record?
# 3. Which products have sales records but are not currently in the warehouse?
# 4. What are all unique products across both datasets?
# 5. Which operation would you use to answer each question?

# 1. Which products exist in both datasets?

common_products = warehouse_products.intersection(sales_products)
print(common_products)

# 2. Which products exist in the warehouse but have no sales record?

products_only_in_warehouse = warehouse_products.difference(sales_products)
print(products_only_in_warehouse)

# 3. Which products have sales records but are not currently in the warehouse?

sales_products_only = sales_products.difference(warehouse_products)
print(sales_products_only)

# 4. What are all unique products across both datasets?

unique_products_in_both = warehouse_products.union(sales_products)
print(unique_products_in_both)

# 5. Which operation would you use to answer each question?
# I would use .intersection(), .difference(), .difference(), and .union()
