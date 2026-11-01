# Lists

# Hands-on Practice

# Q1 — Create and access
# Create:

employees = ["Amit", "Priya", "Rahul", "Neha"]

# Print:
# 1. First employee
# 2. Last employee
# 3. Second employee

print(employees[0])
print(employees[-1])
print(employees[1])

# Q2 — Modify
# Given:

sales = [50000, 75000, 90000]

# Change 75000 to 80000.
# Print the resulting list.

sales[1] = 80000

print(sales)

# Q3 — Slicing
# Given:

numbers = [10, 20, 30, 40, 50, 60]

# Produce: [20, 30, 40]
# using slicing.
# Then produce: [10, 30, 50]
# using slicing with a step.

numbers_1 = numbers[1:4]
numbers_2 = numbers[0::2]

print(numbers_1)
print(numbers_2)

# Q4 — Add employees
# Given:

employees = ["Amit", "Priya"]

# Use:
# 1. append() to add "Rahul"
# 2. extend() to add "Neha" and "Pooja"

# Print the final list.
# Expected: ['Amit', 'Priya', 'Rahul', 'Neha', 'Pooja']

employees.append('Rahul')
employees.extend(['Neha', 'Pooja'])

print(employees)

# Q5 — Remove data
# Given:

employees = ["Amit", "Priya", "Rahul", "Neha"]

# Use:
# - remove() to remove "Priya"
# - pop() to remove the last employee
# Print:
# 1. The removed employee from pop()
# 2. The final list

employees.remove('Priya')
popped_name = employees.pop()

print(popped_name)
print(employees)

# Intermediate
# Q6 — Sales analysis
# Given:

sales = [50000, 120000, 75000, 150000, 90000]

# Using a loop:
# - print every sale >= 100000
# - count how many sales reached the target

# Expected:
# 120000
# 150000
# Target Achieved Count: 2

target_achieved_count = 0

for sale in sales:
  if sale >= 100000:
    print(sale)
    target_achieved_count += 1

print('Target Achieved Count:', target_achieved_count)

# Q7 — List validation
# Given:

employees = ["Amit", "Priya", "Rahul", "Neha"]

# Ask the user for an employee name.
# Check whether the employee exists in the list.

# If found:
# Employee Found

# Otherwise:
# Employee Not Found
# Use in.

user_name = input('Enter Employee Name : ')

if user_name in employees:
  print('Employee Found')
else:
  print('Employee Not Found')

# Using while loop

found = False

while not found:

  search_name = input('Enter Employee Name You Want to Search: ')

  if search_name in employees:
    found = True
    print('Employee Found')
  else:
    print('Employee Name Not Found Enter The Right Name.')

# Interview-Style Problem
# Given:

numbers = [10, 20, 30, 40, 50]

# Create a new list containing only numbers greater than 25.
# Expected: [30, 40, 50]
# For now,
# use a normal for loop. Don't use list comprehension yet.

numbers_greater_than_25 = []

for number in numbers:

  if number > 25:
    numbers_greater_than_25.append(number)

print(numbers_greater_than_25)

# Mini Project — Sales Data Cleaner
# Given:

sales = [50000, -2000, 75000, 0, 120000, -500, 90000]

# Create a new list containing only valid positive sales values.
# Rules:
# - <= 0 → ignore
# - > 0 → add to a new list
# Expected: [50000, 75000, 120000, 90000]
# Then calculate and print:
# 1. Number of valid sales
# 2. Total valid sales
# 3. Average valid sales
# Expected:
# Valid Sales Count: 4
# Total Valid Sales: 335000
# Average Valid Sales: 83750.0
# Try to solve this using the list concepts we've learned today.

valid_sales_count = 0
total_sales = 0

for sale in sales:

  if sale > 0:
    valid_sales_count += 1
    total_sales += sale

avg_sales = float(total_sales / valid_sales_count)

print('Valid Sales Count: ', valid_sales_count)
print('Total Valid Sales: ', total_sales)
print('Average Valid Sales: ', avg_sales)

# Expected Answer:

valid_sales = []

for sale in sales:
    if sale > 0:
        valid_sales.append(sale)

valid_sales_count = len(valid_sales)
total_sales = sum(valid_sales)
average_sales = total_sales / valid_sales_count

print("Valid Sales:", valid_sales)
print("Valid Sales Count:", valid_sales_count)
print("Total Valid Sales:", total_sales)
print("Average Valid Sales:", average_sales)
