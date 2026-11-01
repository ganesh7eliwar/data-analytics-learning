# You can perform unpacking with any iterable data structure in Python—including lists, sets, dictionaries, and strings.
# Here is how unpacking works across different data structures:

# 1. Lists
# Lists behave almost identically to tuples when unpacking in a loop:

employees = [
  ["Raj", "IT", 65000],       # Inner lists instead of tuples
  ["Sneha", "HR", 58000]
]

for name, dept, salary in employees:
  print(f"{name} works in {dept} making ${salary}")

# 2. Dictionaries
# When unpacking dictionaries, you can unpack keys, values, or key-value pairs:

employee_salaries = {"Raj": 65000, "Sneha": 58000}

# Unpacking key-value pairs using .items()

for name, salary in employee_salaries.items():
  print(f"{name}: ${salary}")

# 3. Strings
# Since a string is a sequence of characters, you can unpack individual characters:

code = "IT"
char1, char2 = code  # char1 = 'I', char2 = 'T'

# 4. Advanced: Extended Unpacking with * (The Asterisk)
# If an element has a variable length or extra fields, you can use * to gather remaining values into a list:
# First value -> name, last value -> salary, everything in between -> roles

data = ["Raj", "Developer", "Team Lead", "Scrum Master", 65000]
name, *roles, salary = data

print(name)    # "Raj"
print(roles)   # ["Developer", "Team Lead", "Scrum Master"]
print(salary)  # 65000

# Summary Rule:
# As long as the number of variables on the left matches the number of items in the data structure on the right (or you use * to capture extras),
# Python will successfully unpack it.

# The One-Line Unpacking Method:

employees = [
  ("Raj", "IT", 65000),
  ("Priya", "Finance", None),
  ("Amit", "IT", -5000),
  ("Sneha", "HR", 58000),
  ("Kiran", "Finance", 72000),
  ("Neha", "IT", 0)
]

for name, department, salary in employees:

  if salary is not None and salary > 0:
    print(f"{name} works in {department} making ${salary}")

# Python automatically unpacks the 3 elements of each tuple directly into 
# name, department, and salary as it iterates over the list.
