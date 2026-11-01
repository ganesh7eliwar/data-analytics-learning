# Hands On Practice
# Easy

a = 25
b = 75

c = a + b

print(c)

d = 18
e = 6

f = d * e

print(f)

g = 100
h = 8

i = g / h

print(i)

###############################################################

# Intermediate

product_price = int(input("What's the price of the Product: "))
product_quantity = int(input('Enter Product Quantity: '))

total_amount = product_price * product_quantity

print('Total Amount: ', total_amount)

total_sales = int(input('What are the Total sales: '))
of_months = int(input('Of how many months: '))

monthly_average = total_sales / of_months

print('Monthly Average Sales: ', monthly_average)

###############################################################

# Interview-Style Coding Problem

employee_name = str(input('Enter your name here: '))
monthly_salary = int(input('What is your monthly salary: '))

annual_salary = monthly_salary * 12
monthly_bonus = monthly_salary * .10

print('Annual Salary: ', annual_salary)
print('Monthly Bonus: ', monthly_bonus)

###############################################################

# Mini Project
# Shopping Bill Calculator

product_name = str(input("What's the name of the Product: "))
p_price = int(input('Enter price of the product: '))
p_quantity = int(input('How much quantity do you want?: '))

total_bill = p_price * p_quantity

print('Shopping Bill')
print('-' * 15)
print('Product: ', product_name)
print('Price: ', p_price)
print('Quantity: ', p_quantity)
print('Total: ', total_bill)