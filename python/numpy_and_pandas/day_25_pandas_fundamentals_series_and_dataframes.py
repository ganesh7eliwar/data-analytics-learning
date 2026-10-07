# Pandas Fundamentals: Series & DataFrames
import pandas as pd
import numpy as np

# What is Pandas?
# Pandas is a Python library designed primarily for working with structured/tabular data.
# Think:

# CSV
# Excel
# Database query result
# API data
#         ↓
#      Pandas
#         ↓
# DataFrame

# A DataFrame looks like a table:
#    employee   department   salary
# 0  Amit       IT           75000
# 1  Priya      HR           65000
# 2  Rahul      IT           90000
# 3  Sneha      Finance      85000

# This should immediately remind you of a SQL table.

# Importing Pandas
# The standard convention is:
# import pandas as pd

# pd is the conventional alias.
# Similarly, you've already learned:
# import numpy as np

# So you'll frequently see:
# import numpy as np
# import pandas as pd

# What is a Series?
# A Series is essentially a one-dimensional labeled data structure.
# For example:

sales = pd.Series([100000, 120000, 95000, 150000])
# print(sales)

# You'll see something conceptually like:
# 0    100000
# 1    120000
# 2     95000
# 3    150000
# dtype: int64

# Notice something new:
# 0
# 1
# 2
# 3

# These are the indexes.
# Unlike a basic NumPy array, a Pandas Series has an explicit index associated with its values.

# Series has values + index
# Think of:

sales = pd.Series([100000, 120000, 95000])

# as:
# Index    Value
#   0      100000
#   1      120000
#   2       95000

# You can access:
# sales[0]

# →
# 100000

# You can also inspect:
# sales.index

# and:
# sales.values

# This distinction will become important later.

# print(sales.index)
# print(sales.values)

# Creating a Series with a custom index
# You can specify your own labels:

sales = pd.Series(
  [100000, 120000, 95000],
  index=["Amit", "Priya", "Rahul"]
)

# Now conceptually:
# Amit      100000
# Priya     120000
# Rahul      95000

# Then:
# sales["Priya"]

# returns:
# 120000

# This is one of the advantages of Pandas: you can work with labeled data rather than relying only on numeric positions.

# print(sales)
# print(sales['Priya'])

# Series vs NumPy array
# You should understand the difference.
# NumPy
sales = np.array([100000, 120000, 95000])

# Primarily:
# values

# print(f'Numpy Array: {sales}')

# Pandas Series
sales = pd.Series([100000, 120000, 95000])

# Conceptually:
# index + values

# print(f'Pandas Series: \n{sales}')

# So:
# A Series is a one-dimensional labeled data structure, while a NumPy array is primarily an unlabeled numerical array.

# This is a good interview answer.

# What is a DataFrame?
# A DataFrame is Pandas' main table-like data structure.
# Example:

data = {
  "employee": ["Amit", "Priya", "Rahul", "Sneha"],
  "department": ["IT", "HR", "IT", "Finance"],
  "salary": [75000, 65000, 90000, 85000]}

df = pd.DataFrame(data)
# print(df)

# You'll get something conceptually like:
#   employee department  salary
# 0     Amit         IT   75000
# 1    Priya         HR   65000
# 2    Rahul         IT   90000
# 3    Sneha    Finance   85000

# Now we're working with a proper table.

# DataFrame mental model

# Think of:
# DataFrame
# │
# ├── rows
# │
# ├── columns
# │
# ├── index
# │
# └── values

# For example:
#         employee   department   salary
# index
#   0       Amit       IT         75000
#   1       Priya      HR         65000
#   2       Rahul      IT         90000
#   3       Sneha      Finance    85000

# This is conceptually very close to a SQL result set.

# Creating a DataFrame from a list of dictionaries

# This is extremely important because this structure frequently appears in Python data work.

employees = [
  {"employee": "Amit", "department": "IT", "salary": 75000},
  {"employee": "Priya", "department": "HR", "salary": 65000},
  {"employee": "Rahul", "department": "IT", "salary": 90000},
  {"employee": "Sneha", "department": "Finance", "salary": 85000}
]

df = pd.DataFrame(employees)
# print(df)

# Pandas converts the list of dictionaries into columns.
# Think:
# dictionary keys → columns
# dictionary records → rows

# This is a very useful mental model.

# Inspecting a DataFrame

# Once you receive a dataset, you usually don't immediately start analyzing it.
# First you inspect it.

# head()
# print(df.head())

# Shows the first 5 rows by default.
# You can specify:
# df.head(3)

# tail()
# print(df.tail())

# Shows the last 5 rows by default.
# These are extremely common in analyst workflows.

# shape
# You already know:

# print(f'DataFrame Shape: {df.shape}')

# For example:
# (4, 3)

# means:
# 4 rows
# 3 columns

# This is the same concept you learned with NumPy.

# columns

# print(f'DataFrame Columns: {df.columns}')

# returns the column labels.
# For example:
# Index(['employee', 'department', 'salary'], dtype='object')

# You can convert them to a list:

# converted_to_list = list(df.columns)
# print(f'DataFrame Columns Converted to List: {converted_to_list}')

# index
# print(f'DataFrame Index: {df.index}')

# shows the row index.
# For a default DataFrame:
# 0
# 1
# 2
# 3

# You'll later learn how to change the index when useful.

# dtypes
# This is very important for data analysts.

# print(f'DataTypes: \n{df.dtypes}')

# might return:
# employee       object
# department     object
# salary          int64
# dtype: object

# This tells you the data type of each column.
# Why is this important?
# Suppose salary accidentally arrives as:
# "75000"
# "65000"
# "90000"

# rather than:
# 75000
# 65000
# 90000

# Then salary might be stored as a string/object rather than numeric.
# You can't safely perform numerical analysis until you handle that correctly.
# This is exactly the type of data-quality issue analysts encounter.

# info()
# One of the first commands you should learn when receiving a dataset:

# print('#' * 40)
# print(f'DataFrame Details: {df.info()}\n')
# print('#' * 40)

# It gives you information such as:
# - number of rows
# - column names
# - non-null counts
# - data types
# - memory usage

# Conceptually:
# <class 'pandas.core.frame.DataFrame'>
# RangeIndex: 4 entries
# Data columns:
#  employee       4 non-null
#  department     4 non-null
#  salary         4 non-null
# dtypes...

# For analyst interviews, remember:
# df.info() is useful for understanding the structure, data types, and missingness of a DataFrame.

# describe()
# For numerical columns:

# print(f'Describe Dataframe: {df.describe()}')

# can provide:
# count
# mean
# std
# min
# 25%
# 50%
# 75%
# max

# For example:
# salary
# count       4.00
# mean    78750.00
# std      ...
# min     65000.00
# 25%     ...
# 50%     ...
# 75%     ...
# max     90000.00

# This is extremely useful during initial exploratory analysis.
# Notice how much of this connects directly to your NumPy lesson:
# NumPy             Pandas
# -------------------------
# mean()            describe()
# median()          50%
# std()             std
# min()             min
# max()             max
# percentile()      25%, 50%, 75%

# Selecting a single column
# Suppose:

df = pd.DataFrame({
  "employee": ["Amit", "Priya", "Rahul"],
  "salary": [75000, 65000, 90000]}
)

# You can select salary:

# print(f'Employees Salaries: \n{df["salary"]}')

# This returns a Series.

# That's important:
# DataFrame
#    ↓
# df["salary"]
#    ↓
# Series

# Selecting multiple columns

# print(f'New DataFrame: \n{df[["employee", "salary"]]}')

# Notice the double brackets.
# Why?
# Outer brackets:
# df[ ... ]

# select from the DataFrame.
# Inner brackets:
# ["employee", "salary"]

# represent a list of column names.
# The result is another DataFrame.

"""
A very common interview question
What's the difference between:
df["salary"]

and:
df[["salary"]]

First:
df["salary"]

returns a:
Series

Second:
df[["salary"]]

returns a:
DataFrame

This distinction is worth memorizing.
"""

# Filtering a DataFrame
# Now we're going to connect Pandas directly to what you learned in NumPy.
# Suppose:

df = pd.DataFrame({
   "employee": ["Amit", "Priya", "Rahul", "Sneha"],
   "department": ["IT", "HR", "IT", "Finance"],
   "salary": [75000, 65000, 90000, 85000]
})

# Find employees earning more than ₹80,000:

high_salary = df[df["salary"] > 80000]
# print(f'Employees Earning above 80000: \n{high_salary}')

# Result:
#   employee department  salary
# 2    Rahul         IT   90000
# 3    Sneha    Finance   85000

# Notice how familiar this should feel:
# NumPy:
# sales[sales > 100000]

# Pandas:
# df[df["salary"] > 80000]

# Same fundamental idea:
# condition
#    ↓
# Boolean mask
#    ↓
# filter data

# Multiple conditions in Pandas
# Suppose we want:
# IT employees with salary greater than ₹80,000.

# Use:

result = df[
  (df["department"] == "IT")
  &
  (df["salary"] > 80000)
]

# print(f'Combining Multiple Columns: \n{result}')

# Again:
# & → AND
# | → OR

# This is directly inherited from your NumPy Boolean-filtering knowledge.

# Why parentheses?

# This:
# df["department"] == "IT"
# is one condition.

# And:
# df["salary"] > 80000
# is another.

# We combine them:
# (df["department"] == "IT") & (df["salary"] > 80000)

# The parentheses make the individual Boolean expressions explicit and avoid operator-precedence problems.
# Use them consistently.

"""
Important warning: don't use Python and

This is wrong:
df[(df["department"] == "IT") and (df["salary"] > 80000)]

Use:
df[(df["department"] == "IT") & (df["salary"] > 80000)]

Because Pandas works with element-wise Boolean arrays/Series.
You already learned this with NumPy.
"""

# First analyst workflow
# When you receive a new dataset, a very practical initial sequence is:

# df = pd.DataFrame(employees)
# print(df.head(2))
# print(df.tail(2))
# print(df.shape)
# print(df.columns.tolist())
# print(df.dtypes)
# print(df.info())
# print(df.describe())

# Then begin asking analytical questions.
# For example:
# df[df["salary"] > 80000]

# This is the beginning of actual Pandas-based EDA.

# Hands-On Exercise
# Don't just read this. Create and run the code.
# Q1 — Series fundamentals

# Create:
sales = pd.Series([100000, 120000, 95000, 150000, 110000])

# Print:
# 1. The Series
print(f'Sales Series: \n{sales}')

# 2. sales.index
print(f'Sales Index: \n{sales.index}')

# 3. sales.values
print(f'Sales Values: \n{sales.values}')

# 4. sales.dtype
print(f'Sales DataTypes: \n{sales.dtype}')

# 5. sales.shape
print(f'Sales Shape: \n{sales.shape}')

# 6. The third value
print(f'Third Value: \n{sales[2]}')

# 7. The maximum sales
print(f'Max Sale: \n{sales.max()}')

# 8. The average sales
print(f'Average Sales: \n{sales.mean()}')

# Q2 — Custom index
# Create:

sales = pd.Series(
  [100000, 120000, 95000, 150000],
  index=["Amit", "Priya", "Rahul", "Sneha"]
)

# Then:
# 1. Print the Series.
print(sales)

# 2. Get Priya's sales.
print(f"Priya's Sales: {sales['Priya']}")

# 3. Get Sneha's sales.
print(f"Sneha's Sales: {sales['Sneha']}")

# 4. Calculate total sales.
print(f'Total Sales: {sales.sum()}')

# 5. Calculate average sales.
print(f'Average Sales: {sales.mean()}')

# 6. Find employees with sales greater than ₹100,000.
print(f'Employees with Sales above 100000: \n{sales[sales > 100000]}')

# Q3 — Create a DataFrame
# Create this DataFrame:

employees = [
  {"employee": "Amit", "department": "IT", "salary": 75000},
  {"employee": "Priya", "department": "HR", "salary": 65000},
  {"employee": "Rahul", "department": "IT", "salary": 90000},
  {"employee": "Sneha", "department": "Finance", "salary": 85000},
  {"employee": "Vikram", "department": "IT", "salary": 120000}
]

# Then:
# 1. Print the DataFrame.
emp_df = pd.DataFrame(employees)
print(f'Employees DataFrame: \n{emp_df}')

# 2. Print the first 3 rows.
print(f'First 3 Rows: \n{emp_df.head(3)}')

# 3. Print the last 2 rows.
print(f'Last 2 Rows: \n{emp_df.tail(2)}')

# 4. Print its shape.
print(f'DataFrame Shape: {emp_df.shape}')

# 5. Print its columns.
print(f'DataFrame Columns: {emp_df.columns.tolist()}')

# 6. Print its index.
print(f'DataFrame Index: {emp_df.index}')

# 7. Print its dtypes.
print(f'DataFrame DataType: \n{emp_df.dtypes}')

# 8. Run df.info().
print(f'DataFrame Info: \n{emp_df.info()}')

# 9. Run df.describe().
print(f'DataFrame Details: \n{emp_df.describe()}')

# Q4 — Column selection
# Using the DataFrame:

# 1. Select only salary.
print(emp_df['salary'])

# 2. Select employee and salary.
print(emp_df[['employee', 'salary']])

# 3. Determine the type of:df["salary"]
print(f'Type for df["salary"]: {type(emp_df['salary'])}')

# 4. Determine the type of:df[["salary"]]
print(f'Type for emp_df[["salary"]]: {type(emp_df[['salary']])}')

# Explain the difference.

'''
df['salary'] is a 1D Pandas Series. where as df[['salary']] is a 2D Pandas DataFrame containing only that single column.
'''

# Q5 — Filtering
# Using the same DataFrame:

# Find:
# 1. Employees with salary > ₹80,000
print(f'Employees with salaries Above 80000: \n{emp_df[emp_df['salary'] > 80000]}')

# 2. Employees with salary >= ₹100,000
print(f'Employees with salaries >= 100000: \n{emp_df[emp_df['salary'] >= 100000]}')

# 3. Employees from IT
print(f'Employees From IT: \n{emp_df[emp_df['department'] == 'IT']}')

# 4. IT employees earning > ₹80,000
print(f'IT Employees earning above 80000: \n{emp_df[(emp_df['department'] == 'IT') & (emp_df['salary'] > 80000)]}')

# 5. Employees from IT OR Finance
print(f'Employees from IT or Finance: \n{emp_df[(emp_df['department'] == 'IT') | (emp_df['department'] == 'Finance')]}')

# 6. Employees whose salary is between ₹70,000 and ₹100,000
print(f'Employee Salary Between 70000 and 100000: \n{emp_df[(emp_df['salary'] > 70000) & (emp_df['salary'] < 100000)]}')

# Q6 — Mini analyst exercise
# Using the employee DataFrame, answer:

# 1. How many employees are there?
print(f'Number of Employees: {len(emp_df)}')

# 2. What is the total salary?
print(f'Total Salary: {emp_df['salary'].sum()}')

# 3. What is the average salary?
print(f'Average Salary: {emp_df['salary'].mean()}')

# 4. What is the highest salary?
highest_salary = emp_df['salary']
print(f'Highest Salary: {highest_salary.max()}')

# 5. Who earns the highest salary?
highest_salary_employee = emp_df[
    emp_df["salary"] == highest_salary
]

# 6. Number earning more than 80,000
number_above_80000 = (
    emp_df["salary"] > 80000
).sum()

# 7. Percentage earning more than 80,000
percentage_above_80000 = (
    (emp_df["salary"] > 80000).mean() * 100
)

# 8. Employees in IT
it_employees = emp_df[
    emp_df["department"] == "IT"
]

# 9. IT employees earning more than 80,000
it_high_salary = emp_df[
    (emp_df["department"] == "IT") &
    (emp_df["salary"] > 80000)
]
