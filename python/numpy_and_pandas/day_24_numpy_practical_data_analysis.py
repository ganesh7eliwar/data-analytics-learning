# NumPy Practical Data Analysis

import numpy as np

# Conditional filtering
# Let's start with a realistic sales dataset:

sales = np.array([
  75000,
  120000,
  95000,
  150000,
  85000,
  200000,
  110000
])

# Suppose the business wants:
# Sales transactions greater than ₹100,000.

# We already know:

high_sales = sales[sales > 100000]
# print(high_sales)

# Result:
# [120000 150000 200000 110000]

# The process is:
# sales
#   ↓
# sales > 100000
#   ↓
# Boolean mask
#   ↓
# sales[mask]
#   ↓
# filtered values

# Multiple conditions
# Suppose we want sales:

# Greater than ₹100,000 AND less than ₹180,000.

# Use:

filtered_sales = sales[(sales > 100000) & (sales < 180000)]

# Result:
# [120000 150000 110000]

# Important
# With NumPy arrays, use: & |

# for element-wise conditions.
# Don't use: and or

# for NumPy element-wise filtering.
# So: (sales > 100000) & (sales < 180000)

# is the NumPy equivalent of:
# WHERE sales > 100000
#   AND sales < 180000

# np.where() — extremely useful
# Now suppose the business wants to classify transactions.
# Rules:
# sales >= 100000 → "High"
# sales < 100000  → "Low"

# Instead of filtering the data, we want to create a classification.
# That's where np.where() is useful.

category = np.where(
  sales >= 100000,
  "High",
  "Low"
)

# Result:
# ['Low' 'High' 'Low' 'High' 'Low' 'High' 'High']

# The general structure is:
# np.where(condition, value_if_true, value_if_false)

# Think:
# IF condition
#     THEN value_if_true
#     ELSE value_if_false

# This is conceptually similar to SQL:
# CASE
#     WHEN sales >= 100000 THEN 'High'
#     ELSE 'Low'
# END

# This is a very useful analyst connection.

# Another np.where() example
# Suppose we have:

scores = np.array([
  45,
  72,
  88,
  35,
  91,
  60
])

# We want:
# >= 50 → Pass
# < 50  → Fail

# Use:

result = np.where(
  scores >= 50,
  "Pass",
  "Fail"
)

# print(result)

# Output:
# ['Fail' 'Pass' 'Pass' 'Fail' 'Pass' 'Pass']

# np.where() can also create numeric values
# Suppose:

sales = np.array([80000, 120000, 95000, 150000])

# Business rule:
# Give a 10% discount to customers whose sales are above ₹100,000. Otherwise, give 5%.

# We can calculate:

discount_rate = np.where(
  sales > 100000,
  0.10,
  0.05
)

# Result:
# [0.05 0.10 0.05 0.10]

# Then:

discount_amount = sales * discount_rate
# print(discount_amount)

# This gives the discount amount for every transaction.
# This is a powerful pattern:
# condition
#    ↓
# classify / assign rate
#    ↓
# perform calculation

# Sorting values
# Suppose:

sales = np.array([
  120000,
  75000,
  150000,
  95000,
  200000
])

# Sort ascending:

sorted_sales = np.sort(sales)
# print(sorted_sales)

# Output:
# [ 75000  95000 120000 150000 200000]

# Important:
# np.sort() returns a sorted copy.
# The original array isn't changed.

# print(sales)

# still contains:
# [120000 75000 150000 95000 200000]

# Descending sort
# NumPy doesn't provide a simple:

sorted_sales = np.sort(sales, descending=True)
# print(sorted_sales)

# Instead:
sorted_sales = np.sort(sales)[::-1]

# First:
# np.sort(sales)
# gives ascending order.
# Then:
# [::-1]
# reverses it.
# Result:
# [200000 150000 120000 95000 75000]

# np.argsort() — extremely useful for analysts
# This is an important function.
# Suppose:

sales = np.array([
  120000,
  75000,
  150000,
  95000,
  200000
])

# Run:

indices = np.argsort(sales)
# print(indices)

# Result:
# [1 3 0 2 4]

# What does that mean?
# It gives the indices that would sort the array.
# Look at the original:

# Index    Sales
#   0      120000
#   1       75000
#   2      150000
#   3       95000
#   4      200000

# Sorted order:
# 75000  → index 1
# 95000  → index 3
# 120000 → index 0
# 150000 → index 2
# 200000 → index 4

# Therefore:
# [1, 3, 0, 2, 4]

# Why is argsort() useful?
# Because sometimes you don't just want the sorted values.
# You want to know:
# Which records produced those values?

# For example:
employees = np.array([
  "Amit",
  "Priya",
  "Rahul",
  "Sneha",
  "Vikram"
])

sales = np.array([
  120000,
  75000,
  150000,
  95000,
  200000
])

# Get sorting indices:
order = np.argsort(sales)

# Then:
# print(employees[order])

# Output:
# ['Priya' 'Sneha' 'Amit' 'Rahul' 'Vikram']

# And:
# print(sales[order])

# Output:
# [75000 95000 120000 150000 200000]

# This is an important analytical pattern:
# sort the metric
#       ↓
# get the indices
#       ↓
# apply the same indices to related arrays

# Top performers
# What if we want the top 3 employees?

order = np.argsort(sales)
top_3_indices = order[-3:][::-1]

# print(employees[top_3_indices])
# print(sales[top_3_indices])

# Result:
# ['Vikram' 'Rahul' 'Amit']
# [200000 150000 120000]

# Break it down:
# order[-3:]
# gets the last three indices because ascending sort puts the largest values at the end.

# Then:
# [::-1]
# puts those three in descending order.

# This is useful for:
# - top customers
# - top products
# - highest revenue regions
# - best-performing employees

# Percentage calculation
# This is one of the most common analyst calculations.
# Suppose:

sales_2025 = np.array([
  100000,
  150000,
  200000,
  250000
])

sales_2026 = np.array([
  110000,
  165000,
  180000,
  300000
])

# Percentage growth:

growth = ((sales_2026 - sales_2025) / sales_2025) * 100

# # Result:
# [ 10.  10. -10.  20.]

# Interpretation:
# Product 1 → +10%
# Product 2 → +10%
# Product 3 → -10%
# Product 4 → +20%

# Notice that negative growth is perfectly valid.

# Why subtract first?
# This:

# sales_2026 - sales_2025

# gives absolute change.
# For example:

# 180000 - 200000 = -20000

# Then:
# (-20000 / 200000) * 100

# gives:
# -10%

# So remember:
# Absolute Change
# = New - Old

# Percentage Change
# = (New - Old) / Old × 100

# This formula appears constantly in analyst interviews.

# Descriptive statistics
# NumPy provides several useful statistical functions.

sales = np.array([
  75000,
  120000,
  95000,
  150000,
  85000,
  200000
])

# Total
total_sales = np.sum(sales)
# print(f'Total Sales: {total_sales}')

# Mean
average_sales = np.mean(sales)
# print(f"Average Sales: {average_sales}")

# Median
median = np.median(sales)
# print(f'Median Sales: {median}')

# Standard deviation
standard_deviation = np.std(sales)

# Minimum
minimum_sales = np.min(sales)

# Maximum
maximum_sales = np.max(sales)

# Percentiles
# For example, 75th percentile:
# np.percentile(sales, 75)

# These are foundational descriptive statistics for EDA.

# Mean vs median
# This distinction matters for interviews.
# Suppose:

# Sales:
# 50k
# 60k
# 65k
# 70k
# 500k

# The 500k value is an extreme value.
# The mean gets pulled upward significantly.
# The median is much less affected by the outlier.
# Therefore:
# Mean is sensitive to extreme values, while median is more robust to outliers.

# You should be comfortable explaining this in an analyst interview.

# Counting conditions
# Suppose:

sales = np.array([
  75000,
  120000,
  95000,
  150000,
  85000,
  200000
])

# How many sales are above ₹100,000?
# One approach:

count_of_above_100k = np.sum(sales > 100000)
# print(f'Number of Salve above 1 lakh: {count_of_above_100k}')

# Why does this work?
# The condition:
# sales > 100000

# produces:
# [False, True, False, True, False, True]

# When NumPy sums Boolean values:
# True  → 1
# False → 0

# Therefore:
# 0 + 1 + 0 + 1 + 0 + 1 = 3

# So:
# np.sum(sales > 100000)

# returns:
# 3

# This is a very useful analyst pattern.

# Percentage of records meeting a condition
# Now suppose we want:
# What percentage of transactions exceed ₹100,000?

# We already know:

count = np.sum(sales > 100000)
# print(count)

# Total records:

total = sales.size
# print(total)

# Percentage:

percentage = count / total * 100
# print(percentage)

# Or compactly:

percentage = np.mean(sales > 100000) * 100
# print(percentage)

# Why does that work?
# Because:
# True = 1
# False = 0

# So the mean of the Boolean array is the proportion of True values.
# For:
# [False, True, False, True, False, True]

# mean is:
# 3 / 6 = 0.5

# Then:
# 0.5 × 100 = 50%

# This is a very nice NumPy technique.

# Combining the techniques
# Now let's make this more realistic.

employees = np.array([
  "Amit",
  "Priya",
  "Rahul",
  "Sneha",
  "Vikram",
  "Neha"
])

sales = np.array([
  75000,
  120000,
  95000,
  150000,
  85000,
  200000
])

# Find high performers

high_performer_mask = sales >= 120000

# Then:

employees[high_performer_mask]

# gives:
# ['Priya' 'Sneha' 'Neha']

# And:
# sales[high_performer_mask]

# gives:
# [120000 150000 200000]

# We are applying the same mask to two related arrays.
# That's an important concept.

# Classifying every employee
# We can also create a category:

performance = np.where(
  sales >= 120000,
  "High",
  "Standard"
)

# Result:
# ['Standard' 'High' 'Standard' 'High' 'Standard' 'High']

# Now conceptually we have:
# Employee    Sales     Performance
# Amit        75000     Standard
# Priya       120000    High
# Rahul       95000     Standard
# Sneha       150000    High
# Vikram      85000     Standard
# Neha        200000    High

# This is starting to look like a DataFrame.
# And that's exactly where we're heading.

# One important analyst habit
# When working with related arrays:
# employees_sales_performance

# # they must remain aligned.
# # For example:
# # index 0 → Amit → 75000 → Standard
# # index 1 → Priya → 120000 → High

# If you accidentally sort sales independently:
# np.sort(sales)

# you can destroy the relationship between employees and their sales.
# That's why argsort() is often safer when you need to reorder multiple related arrays:

# order = np.argsort(sales)
# employees = employees[order]
# sales = sales[order]

# The same ordering is applied to both.
# This idea becomes extremely important when we move into Pandas.

# Hands-On Exercise
# Q1 — Conditional filtering
# Create:

sales = np.array([
  75000,
  120000,
  95000,
  150000,
  85000,
  200000,
  110000,
  175000
])

# Find:
# 1. Sales greater than 100000
# 2. Sales between 100000 and 180000
# 3. Number of sales above 100000
# 4. Percentage of sales above 100000

# 1. Sales greater than 100000
sales_greater_than_1_lac = sales[sales > 100000]
print(f'Sales Greater Than 1 Lac: {sales_greater_than_1_lac}')

# 2. Sales between 100000 and 180000
sales_between = sales[(sales > 100000) & (sales < 180000)]
print(f'Sales Between 1 lac & 1.8 lac: {sales_between}')

# 3. Number of sales above 100000
count_of_sales_above_1lac = np.sum(sales > 100000)
print(f'Count of Sales above 1 Lac: {count_of_sales_above_1lac}')

# 4. Percentage of sales above 100000
percentage_of_sales = np.mean(sales > 100000) * 100
print(f'Percentage of Sales above 100000: {percentage_of_sales}')

# Q2 — np.where()
# Using the same sales array:
# Classify each transaction:
# sales >= 150000 → "High"
# sales < 150000  → "Standard"

# Then create another array containing:
# sales >= 100000 → 10% discount
# sales < 100000  → 5% discount

# Calculate the actual discount amount for each transaction.

sales_classification = np.where(
  sales >= 150000,
  'High',
  'Standard'
)

print(f'Sales Classification: {sales_classification}')

discount_classification_sales = np.where(
  sales >= 100000,
  0.10,
  0.05
)

print(f'Discount Classification of Sales: {discount_classification_sales}')

discounted_amount = sales * discount_classification_sales
print(f'Discounted Amount: {discounted_amount}')

# Q3 — Sorting
# Using:
employees = np.array([
  "Amit",
  "Priya",
  "Rahul",
  "Sneha",
  "Vikram",
  "Neha",
  "Karan",
  "Pooja"
])

sales = np.array([
  75000,
  120000,
  95000,
  150000,
  85000,
  200000,
  110000,
  175000
])

# Do the following:
# 1. Sort sales ascending.
sales_ascending = np.sort(sales)
print(f'Ascending Sales: {sales_ascending}')

# 2. Sort sales descending.
sales_descending = np.sort(sales, descending=True)
print(f'Descending Sales: {sales_descending}')

# 3. Use np.argsort() to get the ascending order.
order = np.argsort(sales)
print(order)

# 4. Display employees in ascending sales order.
ascending_employees = employees[order]
print(f'Employees In Ascending Order: {ascending_employees}')

# 5. Display the top 3 employees and their sales, highest first.
top_3 = np.argsort(sales)[-3:][::-1]
print(top_3)

top_3_employees = employees[top_3]
print(f'Top 3 Employees: {top_3_employees}')

top_3_sales = sales[top_3]
print(f'Top 3 Sales: {top_3_sales}')

# employee_details = list(zip(top_3_employees.tolist(), top_3_sales.tolist()))
# print(f'Employees Details: {employee_details}')

# Q4 — Growth analysis
# Create:

sales_2025 = np.array([
  100000,
  150000,
  200000,
  250000,
  300000
])

sales_2026 = np.array([
  110000,
  165000,
  180000,
  300000,
  270000
])

# Calculate:
# 1. Absolute change
# 2. Percentage growth
# 3. Which values experienced negative growth?
# 4. Average percentage growth
# 5. Highest percentage growth

# 1. Absolute change
absolute_change = sales_2026 - sales_2025
print(f'Absolute Change: {absolute_change}')

# 2. Percentage growth
percent_growth = (sales_2026 - sales_2025) / sales_2025 * 100
print(f'Percentage Growth: {percent_growth}')

# 3. Which values experienced negative growth?
negative_growth_values = sales_2025[sales_2026 < sales_2025]
print(f'Values Experienced Negative Growth: {negative_growth_values}')

# 4. Average percentage growth
average_percent_growth = np.mean(percent_growth)
print(f'Average Percent Growth: {average_percent_growth}')

# 5. Highest percentage growth
highest_percent_growth = np.max(percent_growth)
print(f'Highest Percent Growth: {highest_percent_growth}')

# Q5 — Descriptive statistics
# Using:

sales = np.array([
  75000,
  120000,
  95000,
  150000,
  85000,
  200000,
  110000,
  175000
])

# Calculate:
# 1. Mean
# 2. Median
# 3. Standard deviation
# 4. Minimum
# 5. Maximum
# 6. 25th percentile
# 7. 75th percentile

mean_sales = np.mean(sales)
median_sales = np.median(sales)
std_sales = np.std(sales)
min_sales = np.min(sales)
max_sales = np.max(sales)
p_25 = np.percentile(sales, 25)
p_75 = np.percentile(sales, 75)

print(f'Mean: {mean_sales} | Median: {median_sales} | Standard Deviation: {std_sales} | Minimum Sales: {min_sales} | Max Sales: {max_sales} | 25th Percentile: {p_25} | 75th Percentile: {p_75}')

# Then answer: If one extremely large sales value is added to the dataset, which is likely to change more: mean or median? Why?
# If one extremely large sales value is added to the dataset mean is likely to change more because,
# Mean is sensitive to extreme values, while median is more robust to outliers.

# Q6 — Mini analyst project
# Use:

employees = np.array([
  "Amit",
  "Priya",
  "Rahul",
  "Sneha",
  "Vikram",
  "Neha",
  "Karan",
  "Pooja"
])

sales = np.array([
  75000,
  120000,
  95000,
  150000,
  85000,
  200000,
  110000,
  175000
])

# Build an analysis that determines:
# 1. Total sales
total_sales = np.sum(sales)
print(f'Total Sales: {total_sales}')

# 2. Average sales
average_sales = np.mean(sales)
print(f'Average Sales: {average_sales}')

# 3. Median sales
median_sales = np.median(sales)
print(f'Median Sales: {median_sales}')

# 4. Highest sales
highest_sales = np.max(sales)
print(f'Highest Sales: {highest_sales}')

# 5. Lowest sales
lowest_sales = np.min(sales)
print(f'Lowest Sales: {lowest_sales}')

# 6. Number of employees with sales ≥ 100000
total_emp_above_1lac = np.sum(sales > 100000)
print(f'Total Employees Above 1 Lac: {total_emp_above_1lac}')

# 7. Percentage of employees with sales ≥ 100000
percentage_of_sales_above_1lac = np.mean(sales > 100000) * 100
print(f'Percentage of Sales Above 1 Lac: {percentage_of_sales_above_1lac}')

# 8. Names of employees with sales ≥ 100000
sales_above_1lac = employees[sales > 100000]
print(f'Employees with sales above 1lac: {sales_above_1lac}')

# 9. Employee with the highest sales
emp_with_highest_sales = employees[sales == np.max(sales)]
print(f'Employee with Highest Sales: {emp_with_highest_sales}')

# 10. Top 3 employees and their sales
order = np.argsort(sales)[-3:][::-1]
print(order)

top_3_employees = employees[order]
top_3_salaries = sales[order]

top_3_emp_details = list(zip(top_3_employees.tolist(), top_3_salaries.tolist()))
print(f'Top 3 Employees with Sales: {top_3_emp_details}')

# 11. Classify employees as "High" if sales ≥ 150000, otherwise "Standard"
emp_classified = np.where(
  sales >= 150000,
  "High",
  "Standard")

print(f'Employee Classification: {emp_classified}')

# 12. Calculate a 10% bonus for "High" performers and 5% for "Standard" performers
discount_classification = np.where(
  emp_classified == 'High',
  .10,
  .05
)

print(f'Discount Classification: {discount_classification}')
