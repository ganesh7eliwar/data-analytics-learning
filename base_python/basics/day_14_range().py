# Hands-On Practice

# Don't provide explanations only—write and run the programs.
# 🟢 Easy
# Q1. Use range() to print:
# 0
# 1
# 2
# 3
# 4

for number in range(5):
  print(number)

# Q2. Print numbers:
# 1 through 10
# using range().

for number in range(1, 11):
  print(number)

# Q3 Print:
# 2
# 4
# 6
# 8
# 10
# using start, stop, and step.

for number in range(2, 11, 2):
  print(number)

# 🟡 Intermediate
# Q4 — Monthly Reports
# Print:
# Processing Month: 1
# Processing Month: 2
# ...
# Processing Month: 12
# using range().

for number in range(1, 13):
  print('Processing Month: ', number)

# Q5 — Sales Targets
# For:
# for target in range(100000, 500001, 100000):
# print each sales target.

for number in range(100000, 500001, 100000):
  print(number)

# 🔴 Interview-Style Coding Problem
# Using range(), print all multiples of 5 between 5 and 50 inclusive.
# Expected:
# 5
# 10
# 15
# ...
# 50
# Do not manually create a list.

for number in range(5, 51, 5):
  print(number)

# Mini Project — Quarterly Sales Target Generator
# A company wants sales targets for 4 quarters.
# Start at: ₹250,000
# Increase each target by: ₹250,000

for target in range(250000, 1000001, 250000):
  print(target)