import csv

# File Handling & CSV Data in Python

# Hands-On Practice
# Q1 — Basic File Reading
# Assume sales.txt contains:

# 120000
# 85000
# 150000

# Write Python code using with open() to read the entire file and print its contents.

with open('sales.txt', 'r') as file:

  contents = file.read()
  print(contents)

# Q2 — Calculate Total
# Using the same sales.txt, calculate:

# Total = 355000

# Your code should:
# 1. Read the file
# 2. Process each line
# 3. Remove newline/whitespace
# 4. Convert to integer
# 5. Calculate total

with open('sales.txt', 'r') as file:
  total = 0

  for line in file:
    total += int(line.strip())
  print(f'Total = {total}')

# Q3 — CSV Reader
# Given:

# customer,department,sales
# Rahul,IT,120000
# Priya,HR,85000
# Amit,Finance,150000

# Use csv.reader() and print each row.

with open('sales.csv', 'r') as file:
  reader = csv.reader(file)

  for row in reader:
    print(row)

# Q4 — Skip Header
# Modify Q3 so that:
# customer,department,sales
# is not printed.

with open('sales.csv', 'r') as file:
  reader = csv.reader(file)
  next(reader) # skip header

  for row in reader:
    print(row)

# Q5 — DictReader

# Use csv.DictReader() and print:
# Rahul IT 120000
# Priya HR 85000
# Amit Finance 150000

# Remember that sales needs conversion to int.

with open('sales.csv', 'r') as file:
  reader = csv.DictReader(file)

  for row in reader:
    print(row['customer'], row['department'], int(row['sales']))

# Q6 — Filter Sales
# Using DictReader(),
# print only employees/customers whose sales are greater than:
# 100000

# Expected:
# Rahul
# Amit

with open('sales.csv', 'r') as file:
  reader = csv.DictReader(file)

  for row in reader:
    if int(row['sales']) > 100000:
      print(row['customer'])

# Q7 — Data Cleaning
# Suppose the CSV contains:

# customer,sales
# Rahul,120000
# Priya,N/A
# Amit,150000
# Neha,
# Vikas,90000

# Write code that produces:
# [120000, 150000, 90000]

# and counts:
# Invalid rows: 2
# Use try/except.

valid_sales = []
invalid_count = 0

with open('sales.csv', 'r') as file:
  reader = csv.DictReader(file)

  for row in reader:
    try:
      sales = int(row['sales'])
      valid_sales.append(sales)
    except ValueError:
      invalid_count += 1

print(f'Valid Sales: {valid_sales}')
print(f'Invalid Rows: {invalid_count}')

# 2nd Approach:

valid_sales = []
invalid_count = 0

with open('sales.csv', 'r') as file:
  reader = csv.DictReader(file)

  for row in reader:
    value = row["sales"].strip()

    if not value:
      invalid_count += 1
      continue

    try:
      sales = int(value)
      valid_sales.append(sales)
    except ValueError:
      invalid_count += 1

print(f'Valid Sales: {valid_sales}')
print(f'Invalid Rows: {invalid_count}')

# Intermediate Challenge
# Create:

# def analyze_sales_file(filename):

# It should:
# 1. Open the CSV file
# 2. Read it using DictReader
# 3. Convert sales to integer
# 4. Keep only sales greater than 0
# 5. Count malformed sales
# 6. Calculate:
#    - valid count
#    - total sales
#    - average sales
#    - malformed count

# 7. Return:
# valid_sales, count, total, average, malformed_count

# Important edge case
# What happens if there are zero valid sales?
# Don't allow:
# ZeroDivisionError

# Return:
# average = None
# instead.

def analyze_sales_file(filename):

  valid_sales = []
  malformed_count = 0

  with open(filename, 'r') as file:
    reader = csv.DictReader(file)

    for row in reader:

      try:
        sales = int(row['sales'])
        if sales > 0:
          valid_sales.append(sales)

      except ValueError:
        malformed_count += 1

  # Calculate statistics
  valid_count = len(valid_sales)
  total = sum(valid_sales)
  average = total / valid_count if valid_count > 0 else None

  return valid_sales, valid_count, total, average, malformed_count

valid_sales, count, total, average, malformed_count = analyze_sales_file('sales.csv')

print(f'Valid Sales: {valid_sales}')
print(f'Count: {count}')
print(f'Total: {total}')
print(f'Average: {average}')
print(f'Malformed Rows: {malformed_count}')

# Interview Challenge
# You receive:

# employee,department,salary
# Rahul,IT,85000
# Priya,HR,N/A
# Amit,Finance,120000
# Neha,IT,-5000
# Vikas,IT,95000

# Write:
# def analyze_employee_file(filename):

# Requirements:
# - Read using DictReader
# - Convert salary to integer
# - Treat "N/A" as malformed
# - Treat negative salary as business-invalid
# - Keep only valid positive salaries

# - Return:
# valid_employees
# valid_count
# total_salary
# average_salary
# malformed_count
# invalid_count

# For valid employees, preserve:
# (employee, department, cleaned_salary)

def analyze_employee_file(filename):

  valid_employees = []
  valid_salary = []
  malformed_count = 0
  total_count = 0

  with open(filename, 'r') as file:
    reader = csv.DictReader(file)

    for row in reader:

      total_count += 1

      try:
        cleaned_salary = int(row['salary'])
        if cleaned_salary > 0:
          valid_employees.append((row['employee'], row['department'], cleaned_salary))
          valid_salary.append(cleaned_salary)

      except ValueError:
        malformed_count += 1

  valid_count = len(valid_employees)
  total_salary = sum(valid_salary)
  invalid_count = total_count - valid_count
  average_salary = total_salary / valid_count if valid_count > 0 else None

  return valid_employees, valid_count, total_salary, average_salary, malformed_count, invalid_count

valid_employees, valid_count, total_salary, average_salary, malformed_count, invalid_count = analyze_employee_file('employee_details.csv')

print(f'Valid Employees: {valid_employees}')
print(f'Valid Count: {valid_count}')
print(f'Total Salary: {total_salary}')
print(f'Average Salary: {average_salary}')
print(f'Malformed Count: {malformed_count}')
print(f'Invalid Count: {invalid_count}')

# Expected Code:
# import csv

def analyze_employee_file(filename):

    valid_employees = []
    malformed_count = 0
    invalid_count = 0

    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:

            try:
                salary = int(row["salary"])

            except ValueError:
                # Technically invalid data that cannot be converted to an integer
                malformed_count += 1
                continue

            # Numeric, but violates the business rule
            if salary <= 0:
                invalid_count += 1
                continue

            # Valid employee record
            valid_employees.append(
                (
                    row["employee"],
                    row["department"],
                    salary
                )
            )

    valid_count = len(valid_employees)

    total_salary = sum(
        employee[2]
        for employee in valid_employees
    )

    average_salary = (
        total_salary / valid_count
        if valid_count > 0
        else None
    )

    return (
        valid_employees,
        valid_count,
        total_salary,
        average_salary,
        malformed_count,
        invalid_count
    )


# Run the function

valid_employees, valid_count, total_salary, average_salary, malformed_count, invalid_count = analyze_employee_file(
    "employee_details.csv"
)

print(f"Valid Employees: {valid_employees}")
print(f"Valid Count: {valid_count}")
print(f"Total Salary: {total_salary}")
print(f"Average Salary: {average_salary}")
print(f"Malformed Count: {malformed_count}")
print(f"Invalid Count: {invalid_count}")