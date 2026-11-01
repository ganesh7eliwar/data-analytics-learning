# if...elif...else Statement

# Hands-On Practice
# Easy
# 1. Ask the user for their marks.
# Print:
# Marks ≥ 90 → Grade A
# Marks ≥ 75 → Grade B
# Marks ≥ 60 → Grade C
# Otherwise → Grade D

student_marks = int(input('Enter Your Marks: '))

if student_marks >= 90:
    print('Grade A')
elif student_marks >= 75:
    print('Grade B')
elif student_marks >= 60:
    print('Grade C')
else:
    print('Grade D')

# 2. Ask the user for purchase amount.
# ≥ 100000 → Gold Customer
# ≥ 50000 → Silver Customer
# Otherwise → Regular Customer

purchase_amount = int(input('Enter the Purchase Amount: '))

if purchase_amount >= 100000:
    print('Gold Customer!')
elif purchase_amount >= 50000:
    print('Silver Customer!')
else:
    print('Regular Customer!')

# 3. Ask the user for attendance percentage.
# ≥ 90 → Excellent
# ≥ 75 → Good
# ≥ 60 → Average
# Otherwise → Poor

attendance_percentage = float(input('Enter Your Attendance Percentage: '))

if attendance_percentage >= 90:
    print('Excellent!')
elif attendance_percentage >= 75:
    print('Good!')
else:
    print('Average!')

# Intermediate
# 1. Ask the user for monthly salary.
# Print:
# ≥ 100000 → Executive Level
# ≥ 70000 → Senior Level
# ≥ 40000 → Junior Level
# Otherwise → Trainee

monthly_salary = int(input('Enter Your Monthly Salary: '))

if monthly_salary >= 100000:
    print('Executive Level')
elif monthly_salary >= 70000:
    print('Senior Level')
elif monthly_salary >= 40000:
    print('Junior Level')
else:
    print('Trainee')

# 2. Ask the user for years of experience.
# Print:
# ≥ 10 → Expert
# ≥ 5 → Senior
# ≥ 2 → Mid-Level
# Otherwise → Fresher

years_of_experience = int(input('How many years of Experience you Have?: '))

if years_of_experience >= 10:
    print('Expert')
elif years_of_experience >= 5:
    print('Senior')
elif years_of_experience >= 2:
    print('Mid-Level')
else:
    print('Fresher')

# Interview-Style Coding Problem
# Write a program that asks for a student's score.
# Display:
# ≥ 90 → Outstanding
# ≥ 80 → Excellent
# ≥ 70 → Very Good
# ≥ 60 → Good
# Otherwise → Needs Improvement

student_score = int(input('Whats Your Score?: '))

if student_score >= 90:
    print('Outstanding!')
elif student_score >= 80:
    print('Excellent!')
elif student_score >= 70:
    print('Very Good!')
elif student_score >= 60:
    print('Good!')
else:
    print('Needs Improvement!')

# Mini Project
# Employee Performance Rating System
# Ask the user for their annual performance score (0–100).
# Display:
# ≥ 90 → Outstanding Performer
# ≥ 80 → Exceeds Expectations
# ≥ 70 → Meets Expectations
# ≥ 60 → Needs Improvement
# Otherwise → Performance Improvement Plan

performance_score = int(input('Enter Your Annual Performance Score must be between 0 to 100: '))

if performance_score >= 90:
    print('Outstanding Performer!')
elif performance_score >= 80:
    print('Exceeds Expectations!')
elif performance_score >= 70:
    print('Meets Expectations!')
elif performance_score >= 60:
    print('Needs Improvement!')
else:
    print('Performance Improvement Plan!')
