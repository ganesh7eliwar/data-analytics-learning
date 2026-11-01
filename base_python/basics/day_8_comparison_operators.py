# Hands-On Practice
# Easy
# Check whether 25 is greater than 20.

a = 25
b = 20

print('Is 25 greater than 20: ', a > b)

# Check whether 100 is equal to 99.

c = 100
d = 99

print('Is 100 equal to 99: ', c == d)


# Check whether 50 is not equal to 25.

e = 50
f = 25

print('Is 50 not equal to 25: ', e != f)

# Intermediate
# Ask the user for their age and check if they are at least 18.

minimum_age = 18
user_age = int(input('Enter your Age: '))
print('Is Users Age greater than the Minimum Age?: ', user_age >= minimum_age)

# Ask for two product prices and check whether the first price is greater than the second.

product_1 = int(input('Enter the price of the first product: '))
product_2 = int(input('Enter the price of the second product: '))
print('Is the price of the first product is greater than second product?: ', product_1 > product_2)

# Interview-Style Coding Problem
# Write a program that:
# Asks for an employee's monthly salary.
# Checks whether the salary is greater than or equal to ₹50,000.
# Prints the Boolean result.

minimum_salary = 50000
monthly_salary = float(input('Enter your monthly salary here: '))
print('Is the employee salary greater than or equal to 50000?: ', monthly_salary >= minimum_salary)

# Mini Project

monthly_sales = float(input('Enter your monthly sales here: '))
sales_target = 100000
print('Are the Monthly Sales greater than or equal to the Sales Target?: ', monthly_sales >= sales_target)
