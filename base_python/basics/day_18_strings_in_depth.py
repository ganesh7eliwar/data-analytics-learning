# Strings in Depth

# 🧪 Hands-On Practice
# Q1 — Indexing
# Given:

text = "Data Engineering"

# Print:
# 1. First character
# 2. Last character
# 3. Character at index 5

print(text[0])
print(text[-1])
print(text[5])

# Q2 — Slicing
# Using:

text = "Data Engineering"

# Print:
# 1. "Data"
# 2. "Engineering"
# 3. The entire string reversed

print(text[0:5])
print(text[5:])
print(text[::-1])

# Q3 — Cleaning
# Given:

name = "   raj kumar   "

# Create:
# clean_name
# such that the result is:
# Raj Kumar
# Use appropriate string methods.

clean_name = name.strip().title()
print(clean_name)

# Q4 — Standardization
# Given:

departments = ["IT", "it", " It ", "FINANCE", "finance"]

# Create a new list where every department is:
# - stripped
# - lowercase
# Expected: ['it', 'it', 'it', 'finance', 'finance']

standardized_dept = []

for dept in departments:
  # department = dept.lower()
  standardized_dept.append(dept.strip().lower())

print(standardized_dept)

# Through List Comprehension

cleaned_dept = [dept.strip().lower() for dept in departments]

print(cleaned_dept)

# Q5 — Split + Unpacking
# Given:

record = "Raj,IT,65000"

# Extract:
# name
# department
# salary
# using split() and unpacking.
# Then convert salary from string to integer.

name, department, salary = record.split(',')
salary = int(salary)

print(name)
print(department)
print(salary)
# print(type(salary))

# Q6 — Join
# Given:

skills = ["Python", "SQL", "Pandas", "Git"]

# Create:
# Python | SQL | Pandas | Git
# using join().

result = ' | '.join(skills)
print(result)

# Q7 — Validation
# Given:

filename = "sales_2026.csv"

# Check whether:
# 1. It starts with "sales_"
# 2. It ends with ".csv"

print(filename.startswith('sales_'))
print(filename.endswith('.csv'))

# Q8 — Find vs Index
# Given:

text = "Data Engineering"

# Find the position of "Engineering" using: find()
# Then search for "Python" using find().
# What does it return?

print(text.find('Engineering'))
print(text.find('Python'))

# Output: text.find('Engineering') returns 5 and text.find('Engineering') returns -1 it does not raise any error.

# 🧠 Intermediate Challenge — Clean Customer Records
# Given:

customers = [
  " Raj Kumar , Pune , 9876543210 ",
  " PRIYA SHARMA , Mumbai , 9988776655 ",
  " amit patil , Nashik , 9123456789 "
]

# For each customer:
# 1. Split the record by comma.
# 2. Remove surrounding whitespace.
# 3. Convert the name to title case.
# 4. Convert the city to title case.
# 5. Keep the phone number as a cleaned string.
# 6. Print:
# Name: Raj Kumar | City: Pune | Phone: 9876543210
# Do this for all three customers.

for customer in customers:

  name, city, phone = customer.split(',')
  customer_name = name.strip().title()
  customer_city = city.strip().title()
  customer_phone = phone.strip()

  cleaned_customer = f'Name: {customer_name} | City: {customer_city} | Phone: {customer_phone}'
  print(cleaned_customer)

# 🎯 Interview-Style Problem
# Given:

transactions = [
  "TXN001, Raj , 50000",
  "TXN002, PRIYA, 75000",
  "TXN003, amit , -2000",
  "TXN004, Neha, 90000"
  ]

# Write Python code to:
# 1. Extract transaction ID, customer name, and amount.
# 2. Clean the customer name using strip() and title().
# 3. Convert amount from string to integer.
# 4. Print only transactions where amount is greater than 0.
# 5. Calculate the total of valid transaction amounts.
# 6. Print the customer names of valid transactions as: Raj, Priya, Neha using join().
# 7. Explain why the original amount obtained from split() must be converted before doing numerical calculations.

total_valid_txn_amt = 0
valid_customer_names = []

for transaction in transactions:

  txn_number, name, amount = transaction.split(',')
  txn_id = txn_number.strip()
  customer_name = name.strip().title()
  txn_amt = int(amount)

  result = f'{txn_id}, {customer_name}, {txn_amt}'

  if txn_amt > 0:
    total_valid_txn_amt += txn_amt
    valid_customer_names.append(customer_name)
    print(result)

print(total_valid_txn_amt)

result = ', '.join(valid_customer_names)
print(result)
