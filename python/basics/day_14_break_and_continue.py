# Hands-on Practice
# Q1 — Stop at 5
# Write a for loop using:
# range(1, 11)
# Print numbers from 1 onward, but stop completely when the number reaches 5.
# Expected:
# 1
# 2
# 3
# 4

for number in range (1, 11):
  
  if number == 5:
    break

  print(number)

# Q2 — Skip 5
# Write a for loop using:
# range(1, 11)
# Print numbers 1–10 but skip 5.

# for number in range(1, 11):

#   if number == 5:
#     continue

#   print(number)

# Q3 — Skip invalid salaries
# Given:

salaries = [45000, 0, 55000, -100, 70000]

# Use continue to skip salaries that are <= 0.
# Print only valid salaries.

for salary in salaries:

  if salary <= 0:
    continue

  print(salary)

# Intermediate
# Q4 — Stop at first target
# Given:

sales = [50000, 75000, 90000, 120000, 150000]

# Use break to stop when sales first reach or exceed 100000.

for sale in sales:

  if sale >= 100000:
    break

  print(sale)

# Q5 — Process valid sales
# Given:

sales = [50000, -2000, 75000, 0, 120000]

# Use continue to skip invalid sales (<= 0).
# For valid sales:
# - < 100000 → print "Below Target"
# - >= 100000 → print "Target Achieved"

for sale in sales:

  if sale <= 0:
    continue
  elif sale < 100000:
    print(sale, ' Below Target')
  else:
    print(sale, ' Target Achieved')

# Interview-Style Problem
# Create a login system:
# - Correct password = "python123"
# - Maximum 3 attempts
# - Ask the user for the password
# - If correct:
#   - Print "Login Successful"
#   - Stop the loop using break
# - If incorrect:
#   - Print "Incorrect Password"
#   - Increase the attempt counter
# - After 3 failed attempts:
#   - Print "Account Locked"

password = "python123"
attempt = 1

while attempt <= 3:
    entered_password = input("Enter password: ")

    if entered_password == password:
        print("Login Successful")
        break

    print("Incorrect Password")
    attempt += 1

if attempt > 3:
    print("Account Locked")

# Mini Project — Transaction Scanner
# Given:

transactions = [500, 1200, -100, 750, 0, 250000, 900]

# Build a transaction scanner.
# Rules:
# 1. If transaction is <= 0, skip it using continue.
# 2. If transaction is greater than 100000:
#    - print "Suspicious Transaction"
#    - stop processing using break
# 3. Otherwise:
#    - print "Valid Transaction" and the amount.

for transaction in transactions:

  if transaction <= 0:
    continue
  elif transaction >= 100000:
    print('Suspicious Transaction')
    break
  else:
    print('Valid Transaction', transaction)

# Using only if block:

for transaction in transactions:

  if transaction <= 0:
    continue

  if transaction > 100000:
    print("Suspicious Transaction")
    break

  print("Valid Transaction", transaction)
