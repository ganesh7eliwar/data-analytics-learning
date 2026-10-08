import pandas as pd

# Pandas loc and iloc

# Why do we need loc and iloc?
# You already know:
# df["salary"]

# That's excellent for selecting a column.
# But analysts frequently need questions like:
# Give me rows 2–4 and only the employee and salary columns.

# Or:
# Give me the employee in the row whose index is 103.

# Or:
# Give me rows where salary > ₹80,000, but return only employee names.

# This is where .loc and .iloc become extremely useful.

# Our DataFrame
# We'll use this throughout the lesson:

df = pd.DataFrame({
  "employee": ["Amit", "Priya", "Rahul", "Sneha", "Vikram"],
  "department": ["IT", "HR", "IT", "Finance", "IT"],
  "salary": [75000, 65000, 90000, 85000, 120000]
})

# It looks like:
#    employee department  salary
# 0      Amit         IT   75000
# 1     Priya         HR   65000
# 2     Rahul         IT   90000
# 3     Sneha    Finance   85000
# 4    Vikram         IT  120000

# loc — label-based selection
# The basic syntax is:
# df.loc[row_label, column_label]

# For example:

# print(df.loc[2, "employee"])

# Result:
# Rahul

# Why?
# Because:
# index 2 → Rahul

# And:
# "employee"

# is the column we want.

# Selecting a complete row with loc

# print(df.loc[2])

# returns:
# employee        Rahul
# department         IT
# salary          90000

# We're selecting the row whose label is 2.

# Selecting multiple rows

# print(df.loc[[0, 2, 4]])

# returns:
#   employee department  salary
# 0     Amit         IT   75000
# 2    Rahul         IT   90000
# 4   Vikram         IT  120000

# The double brackets mean:
# [0, 2, 4]

# is a list of row labels.

# Selecting rows and columns
# This is where loc becomes powerful.

# print(df.loc[[0, 2, 4], ["employee", "salary"]])

# Result:
#   employee  salary
# 0     Amit   75000
# 2    Rahul   90000
# 4   Vikram  120000

# Read this as:
# From rows 0, 2 and 4, give me the employee and salary columns.

# The structure is:
# df.loc[rows, columns]

# Selecting all rows, specific columns
# Use : for all rows:

# print(df.loc[:, ["employee", "salary"]])

# This means:
# all rows
# +
# employee and salary columns

# Result:
#   employee  salary
# 0     Amit   75000
# 1    Priya   65000
# 2    Rahul   90000
# 3    Sneha   85000
# 4   Vikram  120000

# This is very common in Data Analyst work.

# Selecting specific rows, all columns
# Similarly:

# print(df.loc[[1, 3], :])

# means:
# Rows 1 and 3, all columns.

# loc slicing
# You can slice labels:

# print(df.loc[1:3])

# This is important:
# With loc, the ending label is included.
# So:
# df.loc[1:3]

# includes:
# 1
# 2
# 3

# This differs from ordinary Python slicing.

# Compare with Python slicing
# Normal Python:

# numbers = [10, 20, 30, 40, 50]
# numbers[1:4]

# returns:
# 20, 30, 40

# Index 4 is excluded.
# But:
# df.loc[1:3]

# includes index 3.
# So remember:
# loc label slicing is inclusive of the ending label.

# This is a very common interview question.

# iloc — position-based selection
# Now we have:
# df.iloc[]

# iloc means:
# integer-location based indexing

# It selects based on position, not label.
# Example:
# df.iloc[2]

# returns the third row.
# Why third?
# Because positions are:
# Position 0 → Amit
# Position 1 → Priya
# Position 2 → Rahul
# Position 3 → Sneha
# Position 4 → Vikram

# So:
# print(df.iloc[2])

# → Rahul.

# iloc row + column
# The syntax is:
# df.iloc[row_position, column_position]

# Example:
# df.iloc[2, 0]

# means:
# row position 2
# column position 0

# Result:
# Rahul

# Because:
#           position
# employee      0
# department    1
# salary        2

# Another example
# df.iloc[4, 2]

# means:
# 5th row
# 3rd column

# Result:
# 120000

# Multiple rows and columns with iloc
# df.iloc[[0, 2, 4], [0, 2]]

# Result:
#   employee  salary
# 0     Amit   75000
# 2    Rahul   90000
# 4   Vikram  120000

# Again:
# rows → positions 0, 2, 4
# columns → positions 0, 2

# iloc slicing
# Normal Python slicing rules apply.
# df.iloc[1:4]

# returns positions:
# 1
# 2
# 3

# Position 4 is excluded.
# So:
# iloc → end exclusive
# loc  → end label inclusive

# This distinction is extremely important.

# iloc selecting columns
# Suppose:
# Column position:
# 0 → employee
# 1 → department
# 2 → salary

# Then:
# print(df.iloc[:, 0])

# means:
# All rows, first column.

# Result:
# 0      Amit
# 1     Priya
# 2     Rahul
# 3     Sneha
# 4    Vikram

# And:
# print(df.iloc[:, [0, 2]])

# means:
# All rows, first and third columns.

# The most important difference
# loc
# Uses labels.
# df.loc[2, "salary"]

# means:
# Row label 2, column label "salary".

# iloc
# Uses positions.
# df.iloc[2, 2]

# means:
# Third row, third column.

# Both happen to return:
# 90000

# for our current DataFrame.
# But they are conceptually different.

# Why this distinction matters
# Consider a DataFrame whose index isn't 0,1,2,3...

df = pd.DataFrame({
     "employee": ["Amit", "Priya", "Rahul"],
     "salary": [75000, 65000, 90000]},
     index=[101, 105, 110]
)

# Now:
#      employee  salary
# 101     Amit   75000
# 105    Priya   65000
# 110    Rahul   90000

# loc
# df.loc[105]

# means:
# Give me the row whose label is 105.

# That's Priya.

# iloc
# df.iloc[1]

# means:
# Give me the row at position 1.

# That's also Priya.

# But:
# df.loc[1]
# would fail because there is no label 1.

# This is the fundamental distinction:
# loc  → WHERE IS THE LABEL?
# iloc → WHERE IS THE POSITION?

# loc + Boolean filtering
# Suppose:
# Find employees earning more than ₹80,000, but return only their names and salary.
# Use:

df.loc[
  df["salary"] > 80000,
  ["employee", "salary"]
]

# Result:
#   employee  salary
# 2    Rahul   90000
# 3    Sneha   85000
# 4   Vikram  120000

# This is a very important analyst pattern.
# You should become comfortable reading it:
# df.loc[condition, columns]

# Multiple conditions with loc
# Suppose:
# IT employees earning more than ₹80,000.

# print(df.loc[
#   (df["employee"] == "Rahul") & (df["salary"] > 80000),
#   ["employee", "salary"]
# ])

# Result:
#   employee  salary
# 2    Rahul   90000
# 4   Vikram  120000

# This is almost equivalent to:
# SELECT employee, salary
# FROM employees
# WHERE department = 'IT'
#   AND salary > 80000;

# loc can also modify data
# This is one reason loc is extremely important.
# Suppose Rahul's salary should be:
# 95000

# We can do:
# df.loc[df["employee"] == "Rahul", "salary"] = 95000

# Now Rahul's salary changes.
# This is the beginning of Pandas data cleaning and transformation.
# We'll cover this much more deeply in later lessons.

# Why not just use df[]?
# You can do:
# df[df["salary"] > 80000]

# That's perfectly valid.
# But .loc gives you more explicit control:

# print(df.loc[df["salary"] > 80000, ["employee", "salary"]])

# You can clearly specify:
# rows → condition
# columns → desired columns

# As your analysis becomes more complex, this clarity becomes valuable.

# Common mistake: confusing loc and iloc
# Don't do:
# df.loc[0, 0]

# if "employee" is the column label.
# loc expects labels:
# df.loc[0, "employee"]

# Whereas:
# df.iloc[0, 0]

# uses positions.

# Common mistake: using column names with iloc
# This is invalid:
# df.iloc[:, "salary"]

# because iloc expects integer positions.
# Use:
# df.iloc[:, 2]

# if salary is the third column.
# Or use:
# df.loc[:, "salary"]

# if you want label-based selection.

# A practical decision rule
# When you're unsure:
# Use loc when you think in terms of:
# "Give me the row/column with this label or condition."

# Example:
# df.loc[df["department"] == "IT", ["employee", "salary"]]

# Use iloc when you think:
# "Give me the row/column at this numerical position."

# Example:
# df.iloc[0:3, [0, 2]]

# Quick mental test
# Given:
#      employee department salary
# 101     Amit      IT      75000
# 105     Priya     HR      65000
# 110     Rahul     IT      90000
# 115     Sneha   Finance   85000

# Question:
# What does:
# df.loc[105, "salary"]

# mean?
# Row label 105, salary column.
# Answer:
# 65000

# What does:
# df.iloc[1, 2]

# mean?
# Second row, third column.
# Answer:
# 65000
# Same value, different selection logic.

# Hands-On Exercise
# Use this DataFrame:
df = pd.DataFrame({
  "employee": ["Amit", "Priya", "Rahul", "Sneha", "Vikram"],
  "department": ["IT", "HR", "IT", "Finance", "IT"],
  "salary": [75000, 65000, 90000, 85000, 120000]
})

# Q1 — loc fundamentals
# Using loc:
# 1. Select the row with index 2.
print(df.loc[2])

# 2. Select the employee at index 2.
print(df.loc[2, 'employee'])

# 3. Select the salary at index 4.
print(df.loc[4, 'salary'])

# 4. Select rows 1 and 3.
print(df.loc[[1, 3]])

# 5. Select rows 0, 2, and 4.
print(df.loc[[0, 2, 4]])

# 6. Select employee and salary for rows 0, 2, and 4.
print(df.loc[[0, 2, 4], ['employee', 'salary']])

# Q2 — iloc fundamentals
# Using iloc:

# 1. Select the third row.
print(df.iloc[2])

# 2. Select the third row's employee.
print(df.iloc[2, 0])

# 3. Select the fifth row's salary.
print(df.iloc[4, 2])

# 4. Select rows at positions 1 and 3.
print(df.iloc[[0, 2]])

# 5. Select the first three rows.
print(df.iloc[:3])

# 6. Select all rows but only employee and salary.
print(df.iloc[:, [0, 2]])

# 7. Select the first three rows and first and third columns.
print(df.iloc[:3, [0, 2]])

# Q3 — loc slicing
# Using loc:
# df.loc[1:3]

# Rows Returned:
#   employee department  salary
# 1    Priya         HR   65000
# 2    Rahul         IT   90000
# 3    Sneha    Finance   85000

# Determine which rows are returned.
# Then select:
# employee + salary

print(df.loc[1:3, ['employee', 'salary']])

# for rows 1 through 3.
# Pay attention to the fact that 3 is included.

# Q4 — iloc slicing
# Using iloc:
df.iloc[1:4]

# Returned Rows:
#   employee department  salary
# 1    Priya         HR   65000
# 2    Rahul         IT   90000
# 3    Sneha    Finance   85000

# Determine which rows are returned.
# Then select:
# employee + salary

print(df.iloc[1:4, [0, 2]])

# using column positions.
# Remember:
# iloc uses positional indexing and the ending position is excluded.

# Q5 — Analyst filtering with loc
# Using loc, find:

# 1. Employees with salary > ₹80,000, returning employee and salary.
print(df.loc[df['salary'] > 80000, ['employee', 'salary']])

# 2. IT employees, returning only employee and salary.
print(df.loc[df['department'] == 'IT', ['employee', 'salary']])

# 3. IT employees with salary > ₹80,000, returning only employee and salary.
print(df.loc[(df['department'] == 'IT') & (df['salary'] > 80000), ['employee', 'salary']])

# 4. Employees from HR or Finance, returning employee, department, and salary.
print(df.loc[(df['department'] == 'HR') | (df['department'] =='Finance')])

# 5. Employees with salary between ₹70,000 and ₹100,000, returning only employee and salary.
print(df.loc[(df['salary'] > 70000) & (df['salary'] < 100000), ['employee', 'salary']])

# Q6 — Non-default index challenge
# Create:
df2 = pd.DataFrame({
  "employee": ["Amit", "Priya", "Rahul", "Sneha"],
  "salary": [75000, 65000, 90000, 85000]},
  index=[101, 105, 110, 115]
)

# Now answer:
# 1. Get Priya using loc.
print(df2.loc[105, 'employee'])

# 2. Get Priya using iloc.
print(df2.iloc[1, 0])

# 3. Get Rahul's salary using loc.
print(df2.loc[110, 'salary'])

# 4. Get Rahul's salary using iloc.
print(df2.iloc[2, 1])

# 5. What happens with:df2.loc[1]
# and why?
# It will raise KeyError because we are providing the default index instead of explicitly given index.

# 6. What happens with:df2.iloc[1]
# and why?
# Here python will return the details stored in row 1 as .iloc takes positional parameter.

# Q7 — Mini analyst challenge
# Using the original df, write a small analysis using loc that produces:
# 1. Employees earning more than ₹80,000 → employee + salary
print(df.loc[df['salary'] > 80000, ['employee', 'salary']])

# 2. IT employees earning more than ₹80,000 → employee + salary
print(df.loc[(df['salary'] > 80000) & (df['department'] == 'IT'), ['employee', 'salary']])

# 3. Highest-paid employee → employee + department + salary
print(df.loc[df['salary'].idxmax()])

# 4. Employees earning less than ₹80,000 → employee + salary
print(df.loc[df['salary'] < 80000, ['employee', 'salary']])

# 5. Employees earning ₹80,000–₹120,000 inclusive → employee + salary
print(df.loc[(df['salary'] >= 80000) & (df['salary'] <= 120000), ['employee', 'salary']])
