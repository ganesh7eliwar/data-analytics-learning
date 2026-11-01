# Hands-On Practice

# 🟢 Easy
# Q1 — Counting
# Write a while loop that prints:
# 1
# 2
# 3
# 4
# 5

count = 1

while count <= 5:
  print(count)
  count += 1

# Q2 — Countdown
# Write a while loop that prints:
# 5
# 4
# 3
# 2
# 1

number = 5

while number >= 1:
  print(number)
  number -= 1

# Q3 — Even Numbers
# Use a while loop to print:
# 2
# 4
# 6
# 8
# 10

number = 2

while number <= 10:
  print(number)
  number += 2

# Intermediate
# Q4 — Sales Processing
# Suppose:
# sales_target = 100000
# current_sales = 20000
# Increase current_sales by 20000 during every iteration.
# Continue while:
# current_sales < sales_target
# Print the current sales after each increase.

sales_target = 100000
current_sales = 20000

while current_sales <= sales_target:
  current_sales += 20000
  print(current_sales)

# Q5 — Input Validation
# Ask the user for a percentage.
# Keep asking until they enter a value between: 0 and 100
# Once valid: Valid percentage is printed.

user_percentage = float(input('Enter Your Percentage: '))

while user_percentage < 0 or user_percentage > 100:

  print('Invalid, Enter percentage between 0 to 100.')
  user_percentage = float(input('Try Again! 🙂: '))

print('Your entered percentages are: ', user_percentage)

# Interview-Style Coding Problem
# Create a program that allows 3 login attempts.
# Rules:
# - Ask for a password.
# - Correct password is "python123".
# - If correct → Login Successful
# - If incorrect → allow another attempt.
# - After 3 failed attempts → Account Locked
# Use a while loop.

password = "python123"
attempt = 1
login_successful = False

while attempt <= 3 and not login_successful:
  enter_password = input("Enter Password: ")

  if enter_password == password:
    print("Login Successful")
    login_successful = True
  else:
    print("Incorrect Password")
    attempt += 1

if not login_successful:
  print("Account Locked")

# Using Break Keyword:

attempt = 1

while attempt <= 3:
  enter_password = input("Enter Password: ")

  if enter_password == password:
    print("Login Successful")
    break

  attempt += 1

# Mini Project — Data Validation System
# Create a simple employee-performance validation system.
# Ask the user for an employee performance score.
# Rules:
# - Score must be between 0 and 100.
# - If invalid, keep asking.
# - Once valid:
#   - >= 90 → Outstanding
#   - >= 75 → Excellent
#   - >= 60 → Good
#   - Otherwise → Needs Improvement

performance_score = float(input("Enter Your Score: "))

while performance_score < 0 or performance_score > 100:
    print("Invalid score. Enter a value between 0 and 100.")
    performance_score = float(input("Enter Your Performance Score Again: "))

if performance_score >= 90:
    print("Outstanding")
elif performance_score >= 75:
    print("Excellent")
elif performance_score >= 60:
    print("Good")
else:
    print("Needs Improvement")
