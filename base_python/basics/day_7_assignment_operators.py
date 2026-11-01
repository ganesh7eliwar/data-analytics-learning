# Hands-On Practice
# Easy
# Create a variable score = 50, then increase it by 20 using +=.

score = 50
score += 20
print("Updated score is: ", score)

# Create balance = 1000, then subtract 250 using -=.

balance = 1000
balance -= 250
print("Updated balance is: ", balance)

# Create items = 4, then multiply it by 3 using *=.

items = 4
items *= 3
print("Total items are: ", items)

# Intermediate
# Ask the user for an initial bank balance and a deposit amount. Update the balance using += and display the new balance.

initial_balance = float(input('Enter your Initial Bank Balance Here: '))
deposit_amount = int(input('Enter the amount you wish to Deposit: '))
initial_balance += deposit_amount
print('Your Updated Account Balance is: ', initial_balance)

# Ask the user for a monthly salary, then increase it by ₹2,500 using +=.

monthly_salary = float(input('Enter Your Monthly Salary Here: '))
monthly_salary += 2500
print('Your Updated Monthly Salary is: ', monthly_salary)

# Interview-style Coding problem

monthly_sales = float(input('Enter Your Monthly Sales Here: '))
bonus = 0
bonus += 5000
print('Your Final Bonus Is: ', bonus)

# Mini Project: Savings Tracker

current_savings = float(input('Enter Your Current Savings: '))
monthly_deposit = int(input('Enter the amount you want to Deposit this Month: '))
current_savings += monthly_deposit
print('Your Updated Savings Are: ', current_savings)