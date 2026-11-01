# if...else Statement

# Hands-On Practice
# Easy
# 1. Ask the user for their age. If age ≥ 18: Eligible to Vote Otherwise: Not Eligible to Vote

age = int(input('Enter your age: '))
required_age = 18

if age >= required_age:
    print('Eligible to Vote!')
else:
    print('Not Eligible to Vote!')

# 2. Ask the user for monthly sales. If sales ≥ ₹100,000: Target Achieved Otherwise: Target Not Achieved

monthly_sales = int(input('Enter Your Monthly Sales: '))
required_sales = 100000

if monthly_sales >= required_sales:
    print('Target Achieved!')
else:
    print('Target Not Achieved!')

# 3. Ask for a student's percentage. If percentage ≥ 75: Distinction Otherwise: Keep Working Hard

student_percentage = float(input('Enter Your Percentage: '))
required_percentage = 75

if student_percentage >= required_percentage:
    print('Distinction!')
else:
    print('Keep Working Hard!')

# Intermediate
# 1. Ask for monthly salary. Salary ≥ ₹50,000 Eligible for Bonus Else: Bonus Not Approved.

monthly_salary = int(input('Enter Your Monthly Salary: '))
required_salary = 50000

if monthly_salary >= required_salary:
    print('Eligible for Bonus!')
else:
    print('Bonus Not Approved!')

# 2. Ask for customer spending. Spending ≥ ₹50,000 Premium Customer Else: Regular Customer

customer_spending = int(input('What is your monthly spending: '))
required_spending = 50000

if customer_spending >= required_spending:
    print('Premium Customer!')
else:
    print('Regular Customer!')

# Interview-Style Coding Problem
# Write a program that asks for an employee's years of experience. Experience ≥ 5 Senior Employee Else: Junior Employee

years_of_experience = int(input('How Much Years of Experience do you have?: '))
required_experience = 5

if years_of_experience >= required_experience:
    print('Senior Employee!')
else:
    print('Junior Employee!')

# Mini Project
# Scholarship Decision System Ask the user for: Student Percentage If: Percentage ≥ 75 Print: Scholarship Eligible Else: Scholarship Not Eligible.

scholarship_percentage = float(input('Enter your percentage for Scholarship: '))
minimum_percentage_for_scholarship = 75

if scholarship_percentage >= minimum_percentage_for_scholarship:
    print('Scholarship Eligible!')
else:
    print('Scholarship Not Eligible!')
