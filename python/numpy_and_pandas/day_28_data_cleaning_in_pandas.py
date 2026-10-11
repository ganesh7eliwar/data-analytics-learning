import numpy as np
import pandas as pd

# Data Cleaning in Pandas

df = pd.DataFrame({
    "employee": [
        " Amit ", "PRIYA", "Rahul", "Sneha",
        "Rahul", None, "Vikram"
    ],
    "department": [
        "IT", "hr", "IT ", "Finance",
        "IT ", "HR", None
    ],
    "salary": [
        75000, 65000, 90000, -5000,
        90000, 70000, np.nan
    ],
    "experience": [
        2, 1, 5, 4, 5, -1, 3
    ]
})

print(df)

# This dataset deliberately contains several problems:
# - Leading or trailing spaces in text.
# - Inconsistent capitalization.
# - A missing employee name.
# - A possible duplicate employee record.
# - A negative salary.
# - A missing salary.
# - Negative experience.
# Important: These are not all the same type of problem.
# Some are formatting issues, some are missing data,
# and others require business-rule validation.

# Standardize text with .str.strip() and .str.title()
# Look at these employee values:
# " Amit "
# "PRIYA"
# "Rahul"

# They represent inconsistent text formatting.
# Remove leading and trailing spaces
# df["employee"] = df["employee"].str.strip()

# Examples:
# - " Amit " → "Amit"
# - "Rahul " → "Rahul"
# This does not remove spaces inside a name.
# Standardize capitalization
# df["employee"] = df["employee"].str.title()
# df["department"] = df["department"].str.strip().str.upper()

# Examples:
# Original        Cleaned
# "PRIYA"         "Priya"
# "hr"            "HR"
# "IT "           "IT"
# "Finance"       "FINANCE"

# A common cleaning pattern is:
# df["employee"] = df["employee"].str.strip().str.title()

# Important: String methods generally preserve missing values as missing rather than turning them into text.
# Standardizing capitalization does not resolve missing names.
# Also, .str.title() is not appropriate for every text field.
# Names, product codes, email addresses, and identifiers may each require different rules.

# Detect and remove duplicate records
# Duplicate records can distort counts, totals, and averages.
# Find fully duplicated rows
# df.duplicated()

# This returns a Boolean Series.
# The first occurrence of a row is normally marked False; a later identical row is marked True.

# To display duplicate rows:
# df[df.duplicated()]

# Remove duplicate rows
# clean_df = df.drop_duplicates()

# By default, Pandas keeps the first occurrence and removes later fully duplicated rows.
# Check duplicates using selected columns
# Suppose the same employee may appear more than once, but other columns differ.

# df.duplicated(subset=["employee"])

# To remove duplicates based on employee name:

# clean_df = df.drop_duplicates(
#   subset=["employee"],
#   keep="first"
# )

# Other options:
# - keep="first" — keep the first occurrence.
# - keep="last" — keep the last occurrence.
# - keep=False — mark all occurrences of duplicated keys for removal.
# An important analyst warning
# Two employees can share the same name.
# Removing duplicates based only on employee might delete valid records.
# In real datasets, use a reliable unique identifier when available,
# and determine the business definition of a duplicate before deleting records.

# Handle missing values appropriately
# You've already learned the main tools:

# df.isna().sum()
# df.dropna()
# df.fillna(...)

# Start by assessing missing values:

# print(df.isna().sum())

# You can then choose an approach based on the field and the analysis.
# For example, a missing employee name may make the record difficult to identify.
# A missing salary might be retained in the raw data and imputed only in a separate analytical column.
# Avoid automatically filling every missing numeric field with zero.
# Zero may be a valid measurement, not a representation of missing information.

# Validate business rules
# A dataset can have no missing values and still contain invalid data.
# In our example:
# salary = -5000
# experience = -1

# Both values are suspicious for this employee dataset.
# Identify invalid salaries
# df.loc[df["salary"] < 0]

# Identify invalid experience
# df.loc[df["experience"] < 0]

# Count invalid values
# invalid_salary_count = (df["salary"] < 0).sum()
# invalid_experience_count = (df["experience"] < 0).sum()

# These expressions identify negative values, but they do not automatically tell you the correct replacement.
# A negative salary might be a data-entry error, a refund
# or adjustment in a different business context,
# or an invalid value under the applicable salary rules.
# Best practice: Flag invalid records, investigate their meaning,
# and then correct or exclude them according to documented rules.
# You can also create a validation flag:

# df["invalid_salary"] = df["salary"] < 0

# This retains the record while making the potential problem visible.

# Convert columns to appropriate data types
# Sometimes numeric values are stored as strings, especially after importing a CSV.
# For example:

# df["salary"] = df["salary"].astype("float")

# Use this only when the values are already valid numeric values or missing values.
# If a column contains messy text such as "75,000" or "unknown", direct conversion can fail.
# A safer approach for a salary column containing commas is:
  
# salary_text = df["salary"].astype("string")
# salary_text = salary_text.str.replace(",", "", regex=False)
# df["salary"] = pd.to_numeric(salary_text, errors="coerce")

# errors="coerce" converts values that cannot be parsed into missing values (NaN for typical numeric output).
# That makes the conversion possible,
# but it also means invalid text can become missing data.
# Always check how many values were affected:

# print(df["salary"].isna().sum())
# print(df["salary"].dtype)

# Don't silently convert errors and forget to investigate them.

# Build a cleaning pipeline
# A cleaning pipeline applies several transformations in a deliberate order.
# For our example, we might:
# 1. Copy the raw DataFrame.
# 2. Standardize employee names and departments.
# 3. Detect duplicate records.
# 4. Flag invalid salary and experience values.
# 5. Review missing values.
# 6. Validate the resulting data.

# Here is an example that performs the text standardization
# and flags problems without deleting records or inventing replacements:

# clean_df = df.copy()

# clean_df["employee"] = (clean_df["employee"].str.strip().str.title())
# clean_df["department"] = (clean_df["department"].str.strip().str.upper())
# clean_df["invalid_salary"] = clean_df["salary"] < 0
# clean_df["invalid_experience"] = (clean_df["experience"] < 0)

# print(clean_df)
# print(clean_df.isna().sum())

# This is a deliberately conservative pipeline: it standardizes formatting and flags invalid values while preserving records for review.
# A production-quality cleaning process would also document the duplicate definition,
# missing-value policy, and business rules before deciding which records to remove or modify.

# SQL connection
# Cleaning task               Pandas              SQL equivalent
# Remove surrounding spaces   .str.strip()        TRIM()
# Standardize uppercase       .str.upper()        UPPER()
# Find duplicates             .duplicated()       GROUP BY ... HAVING COUNT(*) > 1
# Detect missing values       .isna()             IS NULL
# Flag negative salary        df["salary"] < 0    salary < 0
# Convert to numeric          pd.to_numeric()     CAST() or TRY_CAST() depending on the database

# Understanding these parallels helps you apply the same data-quality reasoning in both SQL and Pandas.

# Hands-on practice

# Q1 — Text standardization
# Create clean_df = df.copy().
clean_df = df.copy()

# 1. Remove leading and trailing spaces from employee.
clean_df['employee'] = clean_df['employee'].str.strip()

# 2. Standardize employee names using title case.
clean_df['employee'] = clean_df['employee'].str.title()

# 3. Remove surrounding spaces from department.
clean_df['department'] = clean_df['department'].str.strip()

# 4. Convert departments to uppercase.
clean_df['department'] = clean_df['department'].str.upper()

# 5. Display the cleaned columns.
print(clean_df.loc[:, ['employee', 'department']])

# Q2 — Duplicate detection
# Using clean_df:
# 1. Identify fully duplicated rows.
print(clean_df.duplicated())

# 2. Count fully duplicated rows.
number_of_duplicates = clean_df.duplicated().sum()
print(f'Number Of Duplicate Rows: \n{number_of_duplicates}')

# 3. Create dedup_df by removing fully duplicated rows.
dedup_df = clean_df.drop_duplicates()
print(dedup_df)

# 4. Explain why removing duplicates based only on employee name might be unsafe.
'''
Removing duplicates based only on employee might delete valid records.
In real datasets, we should use a reliable unique identifier when available,
and determine the business definition of a duplicate before deleting records.
'''

# Q3 — Missing-value audit
# 1. Count missing values in each column.
count_of_missing_values_in_each_column = clean_df.isna().sum()
print(f'Number of missing values in each Column: \n{count_of_missing_values_in_each_column}')

# 2. Return rows with missing employee names.
rows_with_missing_emp_names = clean_df.loc[clean_df['employee'].isna()]
print(f'Rows with Missing Employee Names: \n{rows_with_missing_emp_names}')

# 3. Return rows with missing salaries.
rows_with_missing_emp_salaries = clean_df.loc[clean_df['salary'].isna()]
print(f'Rows with Missing Employee Salary: \n{rows_with_missing_emp_salaries}')

# 4. Calculate the percentage of missing values in each column.
missing_pct = (clean_df.isna().mean()) * 100
print(f'Percentage of Missing Values in every Column: \n{missing_pct}')

# Q4 — Business-rule validation
# 1. Identify employees with negative salaries.
emp_with_negative_salaries = clean_df.loc[clean_df['salary'] < 0]
print(f'Employees with Negative Salaries: \n{emp_with_negative_salaries}')

# 2. Identify employees with negative experience.
emp_with_negative_experience = clean_df.loc[clean_df['experience'] < 0]
print(f'Employees with Negative Experience: \n{emp_with_negative_experience}')

# 3. Add a Boolean column called invalid_salary.
clean_df['invalid_salary'] = clean_df['salary'] < 0
print(clean_df)

# 4. Add a Boolean column called invalid_experience.
clean_df['invalid_experience'] = clean_df['experience'] < 0
print(clean_df)

# 5. Explain why you should not automatically replace negative salaries with zero.
# Replacing a negative salary with zero without investigation can hide the original data-quality problem
# and introduce a misleading value. Zero might itself be a valid measurement,
# but it isn't automatically the correct replacement for an invalid negative salary.

# Q5 — Data type conversion
# Create a Series:
salary_data = pd.Series(["75000", "65000", "unknown", "85000"])

# 1. Convert it to numeric using pd.to_numeric(..., errors="coerce").
salary_conversion = pd.to_numeric(salary_data, errors="coerce")
print(salary_conversion)

# 2. Count how many values become missing.
print(salary_conversion.isna().sum())

# 3. Explain what errors="coerce" does.
# errors="coerce" converts values that cannot be parsed into missing values (NaN for typical numeric output).

# Q6 — Mini analyst challenge
# Create final_df from the original DataFrame. It must:
# - Preserve the original df.
analysis_df = df.copy()

# - Standardize employee names and departments.
analysis_df["employee"] = (analysis_df["employee"].str.strip().str.title())
analysis_df["department"] = (analysis_df["department"].str.strip().str.upper())

# - Remove fully duplicated rows.
analysis_df = analysis_df.drop_duplicates()
print(analysis_df)

# - Flag negative salaries and negative experience.
invalid_salaries = analysis_df.loc[analysis_df['salary'] < 0]
print(f'Employees with Negative Salaries: \n{invalid_salaries}')

invalid_experience = analysis_df.loc[analysis_df['experience'] < 0]
print(f'Employees with Negative Experience: \n{invalid_experience}')

# - Preserve missing values instead of automatically filling them.
print(analysis_df)

# - Display a missing-value count for the final dataset.
missing_values = analysis_df.isna().sum()
print(missing_values)

# There is no need to delete every invalid record. Focus on making the issues visible and the text consistent.
