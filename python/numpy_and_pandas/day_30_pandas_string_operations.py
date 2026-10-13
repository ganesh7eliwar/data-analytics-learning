import pandas as pd

# Pandas String Operations

# What are Pandas string operations?

# Simple definition: String operations help you clean, standardize, search,
# and modify text values in a Pandas Series.
# Technical definition: Pandas provides the .str accessor to apply string
# methods across values in a Series without needing to process each row manually.
# Why this matters for Data Analysts
# Real-world datasets often contain inconsistent text, such as:

# - "  HYDERABAD" and "hyderabad"
# - "Priya " and "Priya"
# - "Full-Time" and "Full Time"
# - Product categories with different spellings or formats

# These inconsistencies can cause incorrect filtering, grouping, and reporting.
# Let's use one dataset throughout the lesson.

customers = pd.DataFrame({
	"name": [" Amit ", "PRIYA", " Rahul ", "Sneha"],
  "city": ["HYDERABAD", " pune ", "Mumbai", "PUNE"],
  "status": ["Full-Time", "Part-Time", "Full-Time", "Contract"]
})

# print(customers)

# Output:
#     name        city      status
# 0   Amit   HYDERABAD   Full-Time
# 1  PRIYA        pune   Part-Time
# 2  Rahul      Mumbai   Full-Time
# 3  Sneha        PUNE    Contract

# 1. .str.lower() — convert text to lowercase
# Definition: Converts alphabetic characters in strings to lowercase.

# Syntax:
# df["column"].str.lower()

# Example:

# customers["city"].str.lower()

# Output:
# 0    hyderabad
# 1         pune
# 2       mumbai
# 3         pune
# Name: city, dtype: object

# The original DataFrame is unchanged unless you assign the result.
# To save the changes:

# customers["city"] = customers["city"].str.lower()
# print(customers)

# This makes city names consistent in lowercase.
# Interview point: .str.lower() standardizes capitalization, but it does not remove extra spaces.

# .str.strip() — remove leading and trailing spaces
# Definition: Removes whitespace from the beginning and end of each string.

# Syntax:
# df["column"].str.strip()

# Example:
# customers["name"].str.strip()

# Output:
# 0     Amit
# 1    PRIYA
# 2    Rahul
# 3    Sneha
# Name: name, dtype: object

# The leading and trailing spaces are removed, but capitalization remains unchanged.
# Save the result:

# customers["name"] = customers["name"].str.strip().str.title()
# print(customers)

# Important distinction: strip() removes spaces at the ends,
# not spaces between words. For example, "Amit Kumar" remains "Amit Kumar".

# .str.replace() — replace text within strings
# Definition: Replaces matching text with another value.
# Syntax:

# df["column"].str.replace(old_text, new_text)

# Example: Standardize employment status by replacing hyphens with spaces.
# customers["status"].str.replace("-", " ")

# Output:
# 0    Full Time
# 1    Part Time
# 2    Full Time
# 3     Contract
# Name: status, dtype: object

# To save the changes:

customers["status"] = customers["status"].str.replace("-", " ")
# print(customers)

# Here, "-" is the text to find, and " " is its replacement.
# By default, this operation replaces literal text in modern Pandas versions (regex=False).
# Practical example: You could standardize "Full-Time" and "Part-Time" to "Full Time" and "Part Time" for reporting.

# .str.contains() — check whether text contains a pattern
# Definition: Checks whether each string contains the specified text or pattern.

# Syntax:
# df["column"].str.contains("text")

# Example: Find customers whose city contains "pune".

# customers["city"].str.contains("pune")

# Output:
# 0    False
# 1     True
# 2    False
# 3     True
# Name: city, dtype: bool

# The result is a Boolean Series:
# - True: the city contains "pune".
# - False: the city does not contain "pune".
# You can use it to filter rows:

pune_customers = customers[
  customers["city"].str.contains("pune")
]

# print(pune_customers)

# Output:
#       name    city     status
# 1    PRIYA    pune  Part-Time
# 3    Sneha    PUNE   Contract

# Important: .str.contains() is case-sensitive by default. In this example,
# it matches "pune" in the second row but not "PUNE" in the fourth row.
# Also, if the column contains missing values,
# the result can depend on the Series data type and missing-value representation.

# Quick comparison

# Method            Purpose	Example
# .str.lower()      Convert text to lowercase                   "PUNE"        "pune"
# .str.strip()      Remove outer whitespace                   " Amit "        "Amit"
# .str.replace()    Replace matching text                  "Full-Time"   "Full Time"
# .str.contains()   Check whether text contains a pattern       "pune"          True

# Interview tip: These methods return transformed values or Boolean results.
# To persist a transformation, assign the result back to the column.

# Hands-on practice

sales = pd.DataFrame({
  "customer": [" Amit ", "PRIYA", " Rahul ", "Sneha"],
  "city": ["PUNE", "mumbai", " Pune ", "HYDERABAD"],
  "category": ["Full-Time", "Part-Time", "Full-Time", "Contract"]
})

# Q1. (2 marks)
# Write code to convert all values in the customer column to lowercase. Show the expected output.

sales['customer'] = sales['customer'].str.lower()
# print(f"Output: \n{sales}")

# Q2. (2 marks)
# Write code to remove leading and trailing spaces from the city column and save the result back to that column.

sales['city'] = sales['city'].str.strip()
# print(f"Output: \n{sales}")

# Q3. (2 marks)
# Write code to replace "-" with " " in the category column. Show the expected output.

sales['category'] = sales['category'].str.replace("-", " ")
# print(f'Output: \n{sales}')

# Q4. (2 marks)
# Write code to select rows where city contains "PUNE".
# Remember that .str.contains() is case-sensitive by default. Use the original dataset as given.

pune_customers = sales[
  sales['city'].str.contains('PUNE')
]
print(f"Output: \n{pune_customers}")
