# If Statement

# Hands-On Practice
# Easy

# 1. Ask the user for their age. If the age is 18 or above, print: Eligible to Vote

age = int(input('Enter you Age: '))
minimum_age = 18

if age >= minimum_age:
    print('You are Eligible to Vote.')

# 2. Ask the user for their monthly sales. If the sales are ₹100,000 or more, print: Sales Target Achieved

monthly_sales = int(input('Enter Your Monthly Sales Here: '))
sales_target = 100000

if monthly_sales >= sales_target:
    print('Sales Target Acheived')

# 3. Ask the user for a student's percentage. If the percentage is 75 or more, print: Distinction

student_percentage = float(input('Enter Your Percentage: '))
required_percentage = 75

if student_percentage >= required_percentage:
    print('Distinction.')

# Intermediate
# 1. Ask the user for their monthly salary. If the salary is ₹50,000 or more, print: Eligible for Bonus

monthly_salary = float(input('Enter your monthly salary Here: '))
require_salary = 50000

if monthly_salary >= require_salary:
    print('Eligible for Bonus.')
