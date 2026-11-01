# Writing Files & Exporting Clean Data

# Hands-On Practice
# Q1 — Write a Text Report
# Create:
# sales_report.txt

# containing:
# Sales Report
# Total Sales: 355000
# Average Sales: 118333.33

# Use:
# with open(...)

import csv

with open('sales_report.txt', 'w', newline='') as file:
  writer = csv.writer(file)

  writer.writerow(['Sales Report'])
  writer.writerow(['Total Sales: 355000'])
  writer.writerow(['Average Sales: 118333.33'])

# Q2 — Write a CSV
# Create:

# sales_output.csv

# with:
# customer,department,sales
# Rahul,IT,120000
# Priya,HR,85000
# Amit,Finance,150000

# Use csv.writer().

import csv

with open('sales_output.csv', 'w', newline='') as file:
  writer = csv.writer(file)

  writer.writerow(['customer', 'department', 'sales'])

  writer.writerow(['Rahul', 'IT', 120000])
  writer.writerow(['Priya', 'HR', 85000])
  writer.writerow(['Amit', 'Finance', 150000])

# Q3 — writerows()
# Create a list:

rows = [
  ["Rahul", "IT", 120000],
  ["Priya", "HR", 85000],
  ["Amit", "Finance", 150000]
]

# Write all three rows using one writerows() call.

with open('sales_output.csv', 'w', newline='') as file:
  writer = csv.writer(file)

  writer.writerows(rows)

# Q4 — DictWriter
# Create:
# employee_output.csv
# using csv.DictWriter().

# Columns:
# employee,department,salary

# Write these employees:
# Rahul,IT,85000
# Amit,Finance,120000
# Vikas,IT,95000

with open('employee_output.csv', 'w', newline='') as file:
  fieldnames = ['employee', 'department', 'salary']

  writer = csv.DictWriter(
    file,
    fieldnames=fieldnames
  )

  writer.writeheader()

  writer.writerow({
    "employee": 'Rahul',
    "department": 'IT',
    "salary": 85000
  })

  writer.writerow({
      "employee": 'Amit',
      "department": 'Finance',
      "salary": 120000
    })

  writer.writerow({
      "employee": 'Vikas',
      "department": 'IT',
      "salary": 95000
    })

# Q5 — Clean and Export
# Given:
# employee,department,salary
# Rahul,IT,85000
# Priya,HR,N/A
# Amit,Finance,120000
# Neha,IT,-5000
# Vikas,IT,95000

# Write a program that:
# 1. Reads employee_details.csv
# 2. Uses DictReader
# 3. Converts salary to integer
# 4. Removes malformed salaries
# 5. Removes salaries <= 0
# 6. Writes valid records to:
# clean_employees.csv

# Expected file:
# employee,department,salary
# Rahul,IT,85000
# Amit,Finance,120000
# Vikas,IT,95000

with open('employee_details.csv', 'r') as source_file, \
  open('clean_employees.csv', 'w', newline='') as destination_file:

    reader = csv.DictReader(source_file)
    fieldnames = ['employee', 'department', 'salary']

    writer = csv.DictWriter(
      destination_file,
      fieldnames=fieldnames
    )

    writer.writeheader()

    for row in reader:

      try:
        salary = int(row['salary'])
      except ValueError:
        continue

      if salary <= 0:
        continue

      writer.writerow({
        "employee": row['employee'],
        "department": row['department'],
        "salary": salary
      })

# Intermediate Challenge
# Create:

# def clean_and_export_employees(input_file, output_file):

# Requirements:
# - Read input using DictReader
# - Write output using DictWriter

# - Preserve:
#   - employee
#   - department
#   - cleaned salary

# - Count:
#   - valid records
#   - malformed records
#   - business-invalid records

# - Return:
# valid_count, malformed_count, invalid_count

def clean_and_export_employees(input_file, output_file):
  valid_count = 0
  malformed_count = 0
  business_invalid_count = 0

  with open(input_file, 'r') as source_file, \
    open(output_file, 'w', newline='') as destination_file:

      reader = csv.DictReader(source_file)
      fieldnames = ['employee', 'department', 'salary']

      writer = csv.DictWriter(
        destination_file,
        fieldnames=fieldnames
      )

      writer.writeheader()

      for row in reader:

        try:
          salary = int(row['salary'])
        except ValueError:
          malformed_count += 1
          continue

        if salary <= 0:
          business_invalid_count += 1
          continue

        writer.writerow({
          "employee": row['employee'],
          "department": row['department'],
          "salary": salary
        })

        valid_count += 1

  return valid_count, malformed_count, business_invalid_count

valid_count, malformed_count, business_invalid_count = clean_and_export_employees('employee_details.csv', 'clean_employees.csv')

print(f"Valid records: {valid_count}")
print(f"Malformed records: {malformed_count}")
print(f"Business-invalid records: {business_invalid_count}")
