# Dictionaries Fundamentals

# Dictionary Syntax

# Basic structure:

# dictionary = {
#   key1: value1,
#   key2: value2,
#   key3: value3
# }

# Example:

customer = {
  "id": 101,
  "name": "Priya",
  "city": "Mumbai"
}

# Notice the syntax:
# { key: value }

# 🧪 Hands-On Practice

# Q1 — Create and access
# Create this dictionary: employee

# with:
# - name → "Raj"
# - age → 30
# - department → "IT"
# - salary → 75000

# Then print:
# 1. Name
# 2. Department
# 3. Salary

employee = {
  "Name": 'Raj',
  "Age": 30,
  "Department": 'IT',
  "Salary": 75000
}

print( employee["Name"])
print(employee["Department"])
print(employee["Salary"])

# Q2 — Update
# Given:

employee = {
  "name": "Raj",
  "department": "IT",
  "salary": 75000
}

# Update:
# salary → 85000

# Then add:
# city → "Mumbai"

# Print the final dictionary.

employee["salary"] = 85000
employee["city"] = 'Mumbai'

print(employee)

# Q3 — Add and delete
# Given:

employee = {
  "name": "Priya",
  "department": "Finance",
  "salary": 90000
}

# 1. Add "experience": 5
# 2. Delete "department"
# 3. Print the final dictionary.

del employee["department"]
employee["experience"] = 5

print(employee)

# Q4 — get()
# Given:

employee = {
  "name": "Amit",
  "salary": 70000
}

# Retrieve:
# department

# using get().
# If it doesn't exist, return:
# "Not Assigned"

print(employee.get("Department", "Not Assigned"))

# Q5 — pop()
# Given:

employee = {
  "name": "Neha",
  "department": "HR",
  "salary": 65000
}

# Use pop() to remove "salary".
# Store the removed salary in:removed_salary

# Then print:
# 1. removed_salary
# 2. Remaining dictionary

removed_salary = employee.pop("salary")

print(removed_salary)
print(employee)

# Q6 — Membership
# Given:

employee = {
  "name": "Raj",
  "department": "IT",
  "salary": 75000
}

# Check whether:
# 1. "salary" is a key
# 2. "city" is a key
# Use in.

print("salary" in employee)
print("city" in employee)

# 🧠 Intermediate Challenge — Employee Record
# Create this dictionary:

employee = {
  "id": 101,
  "name": "Raj",
  "department": "IT",
  "salary": 75000,
  "skills": ["Python", "SQL", "Git"]
}

# Then:
# 1. Print the employee's name.
# 2. Print the employee's first skill.
# 3. Increase salary to 85000.
# 4. Add "experience": 2.
# 5. Check whether "email" exists.
# 6. Use get() to retrieve email with "Not Provided" as the default.
# 7. Print the final dictionary.
# This combines:
# - dictionary
# - list
# - indexing
# - mutation
# - get()
# - membership

print(employee["name"])
print(employee["skills"][0])

employee['salary'] = 85000
employee['experience'] = 2

print('email' in employee)
print(employee.get('email', 'Not Provided'))
print(employee)


# 🎯 Interview-Style Problem
# Consider:

# employee = {
#   "name": "Priya",
#   "department": "Finance",
#   "salary": 95000
# }

# Answer these:
# 1.What does this return?
# employee["salary"]

# Output: 95000

# 2. What happens here?
# employee["city"]

# Output: It will return a keyerror.

# 3. What does this return?
# employee.get("city")

# Output: It will return none in the result set

# 4. What does this return?
# employee.get("city", "Unknown")

# Output: it will return Unknown in the result set

# 5. What's the difference between:
# employee["city"]
# and:
# employee.get("city")

# Output : The first expression will return keyerror and the second expression will return a none in the result set.
