# Hands on Practice
# Easy

str_number = '50'

str_number = int(str_number)
print("Type of str_number is: ", type(str_number))

int_number = 75

int_number = str(int_number)
print("Type of int_number is: ", type(int_number))

float_number = '99.9'

float_number = float(float_number)
print('Type of float_number is: ', float_number)

# Intermediate

age = input('What is your age: ')

age = int(age)
print('Age after adding 5: ', age + 5)

product_price = input('What is the price of the Product: ')

product_price = float(product_price)
print('Product Price after adding 100: ',  product_price + 100)

# Interview-Style Coding Problem / Mini Project

employee_name = input('Enter Your Name here: ')
monthly_salary = input('Add your monthly salary here: ')
monthly_salary = int(monthly_salary)
annual_salary = monthly_salary * 12

print('Dear Employee', employee_name, 'Your Annual Salary is: ', annual_salary)
