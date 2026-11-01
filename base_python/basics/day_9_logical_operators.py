# Hands-On Practice
# Easy
# 1.
# Check whether:
# 25 > 20
# AND
# 50 > 30

first_condition = 25 > 20
second_condition = 50 > 30

print('Evaluate these conditions: ', first_condition and second_condition)

# 2.
# Check whether:
# 10 > 20
# OR
# 15 < 20

third_condition = 10 > 20
fourth_condition = 15 < 20

print('Evaluate these conditions: ', third_condition or fourth_condition)

# 3.
# Print the opposite of:
# 25 > 20
# using not.

print('Evaluate this condition: ', not first_condition)

# Intermediate
# 1.
# Ask the user for:
# Age
# Driving Test Result (True or False)
# Check whether the user is eligible for a driving license.
# (For this lesson, you can directly compare the entered text to "True".)
# Example:
# passed_test = input("Passed driving test (True/False): ")
# print(age >= 18 and passed_test == "True")

eligible_age = 18
driving_test = True

age = int(input('Enter Your Age Here: '))
print('Are you Eligible to Drive: ', age >= eligible_age and driving_test)

# Ask the user for:
# City
# Check whether the city is either:
# Hyderabad
# Bengaluru
# using or.

city = input('Enter your cith (Hyderabad or Bengalure): ')
print("I'll get Job either in Hyderabad or in Bengaluru: ", city == 'Hyderabad' or city == 'Bengaluru')

# Interview-Style Coding Problem
# Write a program that:
# Asks for:Monthly Sales
# Customer Rating
# Check whether:
# Sales ≥ ₹100,000
# AND
# Rating ≥ 4.5
# Print the Boolean result.

m_sales = 100000
c_rating = 4.5

monthly_sales = float(input('Enter Monthly Sales: '))
customer_rating = float(input('Enter Customer Rating: '))

print('Are you eligible for the Reward: ', monthly_sales >= m_sales and customer_rating >= c_rating)

# 13. Mini Project
# Mini Project: Scholarship Eligibility Checker
# Create a program that asks for:
# Student Percentage
# Attendance Percentage
# Eligibility Rules:
# Percentage ≥ 75
# Attendance ≥ 80
# Both conditions must be satisfied.
# Print the Boolean result.

required_percentage = 75
required_attendance = 80

student_percentage = float(input('Enter Your Percentage Here: '))
student_attendance = float(input('Enter Your Attendance Here: '))

print('Are you Eligible for the Scholarship?: ', student_percentage >= required_percentage and student_attendance >= required_attendance)
