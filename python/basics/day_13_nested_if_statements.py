# Nested If

# Hands-On Practice
# Easy
# 1. Ask the user for: Age, Citizenship (True or False)
# Rules: Age ≥ 18 If yes, check citizenship. If citizen is True, print: Eligible to Vote

age = int(input('Enter Yor Age: '))
if age >= 18:
    citizenship = input('Are You a Citizen of India, Enter Yes or No: ')
    if citizenship == 'Yes':
        print('Eligible to Vote.')

# 2. Ask for: Monthly Income, Credit Score
# Rules: Income ≥ ₹40,000 Then check credit score. Credit Score ≥ 750 Print: Loan Approved

monthly_income = int(input('Enter Your Monthly Income: '))
if monthly_income >= 40000:
    credit_score = int(input('Enter Your Credit Score: '))
    if credit_score >= 750:
        print('Loan Approved')

# 3. Ask for: Student Percentage, Attendance
# Rules: Percentage ≥ 75 Then Attendance ≥ 80 Print: Eligible for Scholarship

student_percentage = float(input('Enter Your Percentage: '))
if student_percentage >= 75:
    attendance = int(input('Enter Your Attendance: '))
    if attendance >= 80:
        print('Eligible for Scholarship!')

# Intermediate
# 1. Ask for: Monthly Salary Years of Experience
# Rules: Salary ≥ ₹70,000 Then Experience ≥ 5 Print: Eligible for Promotion

monthly_salary = int(input('Enter Your Monthly Salary: '))
if monthly_salary >= 70000:
    total_experience = int(input('How many years of experience do you have?: '))
    if total_experience >= 5:
        print('Eligible for Promotion!')

# 2. Ask for: Purchase Amount, Number of Orders
# Rules: Purchase ≥ ₹100,000 Orders ≥ 20 Print: VIP Customer

purchase_amount = int(input('How much Amount you Spent on Purchase so far?: '))
if purchase_amount >= 100000:
    number_of_orders = int(input('How many Orders you placed so far?: '))
    if number_of_orders >= 20:
        print('Congrats you are a VIP Customer!')

# Interview Coding Problem
# Write a program that asks for: Employee Performance Score, Attendance Percentage
# Rules: Performance ≥ 85, Attendance ≥ 90 Print: Outstanding Employee

employee_performance_score = int(input('What is your Employee Performance Score?: '))
if employee_performance_score >= 85:
    attendance_percentage = float(input('What is the percentage of your Attendance?: '))
    if attendance_percentage >= 90:
        print('Outstanding Employee!')

# Mini Project: University Admission System
# Ask for: Percentage, Entrance Exam Score
# Rules: Percentage ≥ 75, Entrance Score ≥ 80 Print: Admission Granted

percentage = float(input('Enter Your Percentage: '))
if percentage >= 75:
    entrance_exam_score = int(input('What was your Entrance Exam Score?: '))
    if entrance_exam_score >= 80:
        print('Congratulations, Admission Granted!')
