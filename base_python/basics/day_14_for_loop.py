# Hands-On Practice
# Easy
# Q1. Problem: Create cities = ["Hyderabad", "Pune", "Bengaluru", "Mumbai"]. Use a for loop to print every city.
# Solution:

cities = ["Hyderabad", "Pune", "Bengaluru", "Mumbai"]

for city in cities:
    print(city)

# Q2. Problem: Create sales = [25000, 35000, 45000, 55000]. Print every sales amount.
# Solution:

sales = [25000, 35000, 45000, 55000]

for sale in sales:
    print(sale)

# Q3. Problem: Create employees = ["Rahul", "Priya", "Amit", "Neha"]. Print each name formatted as "Employee: <Name>".
# Solution:

employees = ["Rahul", "Priya", "Amit", "Neha"]

for employee in employees:
    print("Employee :", employee)

# Intermediate
# Q4 — Sales Target
# Given:
# sales = [75000, 120000, 95000, 140000, 85000]
# For each value:
# - ≥ ₹100,000 → Target Achieved
# - Otherwise → Target Not Achieved
# Include the sales amount in your output.

for sale in sales:
    if sale >= 100000:
        print(sale, "- Target Achieved")
    else:
        print(sale, "- Target Not Achieved")

# Q5 — Employee Salary Classification
# Given:
salaries = [35000, 55000, 80000, 45000, 100000]
# For each salary:
# - ≥ ₹50,000 → Above Threshold
# - Otherwise → Below Threshold

for salary in salaries:
    if salary >= 50000:
        print(salary, "- Above Threshold")
    else:
        print(salary, "- Below Threshold")

# Interview-Style Problem
# Given:
customer_spending = [25000, 75000, 125000, 50000, 150000]
# Classify every customer:
# ≥ 100000 → Premium Customer
# ≥ 50000  → Gold Customer
# Otherwise → Regular Customer
# Use:
# - for
# - if
# - elif
# - else
# Do not provide the answers until you've attempted them.

for spending in customer_spending:
    if spending >= 100000:
        print(spending, "Premium Customer")
    elif spending >= 50000:
        print(spending, "Gold Customer")
    else:
        print(spending, "Regular Customer")

# Mini Project – Branch Sales Performance Analyzer
# Problem: Analyze monthly sales for different branches using branch_sales = [85000, 125000, 65000, 180000, 95000, 110000].
# ≥ 150000 → Outstanding
# ≥ 100000 → Target Achieved
# Otherwise → Below Target
# Solution:

branch_sales = [85000, 125000, 65000, 180000, 95000, 110000]

for sale in branch_sales:
    if sale >= 150000:
        print("Sales :", sale, "- Outstanding")
    elif sale >= 100000:
        print("Sales :", sale, "- Target Achieved")
    else:
        print("Sales :", sale, "- Below Target")
