import numpy as np
import pandas as pd

# Handling Missing Values in Pandas

# What is a missing value?
# Consider this employee dataset:

df = pd.DataFrame({
  "employee": ["Amit", "Priya", "Rahul", "Sneha", "Vikram"],
  "department": ["IT", "HR", None, "Finance", "HR"],
  "salary": [75000, 65000, np.nan, 85000, 70000],
  "experience": [2, 1, 5, np.nan, 3]
})

# print(df)

# Conceptually, the data looks like this:
# employee	department	salary	experience
# Amit	IT	75,000	2
# Priya	HR	65,000	1
# Rahul	Missing	Missing	5
# Sneha	Finance	85,000	Missing
# Vikram	HR	70,000	3
# Here, None and np.nan represent missing values.
# Pandas also supports pd.NA, a dedicated missing-value marker used in several Pandas data types.
# Important: A missing value is not the same as zero, an empty string, or the text "Unknown".
# Those may represent different business meanings.

# Detecting missing values
# These are your first essential methods.
# isna() and isnull()

# print(df.isna())
# Returns a Boolean DataFrame: True where a value is missing and False otherwise.

# isnull() is an equivalent alias:
# print(df.isnull())

# Example output:
# employee	department	salary	experience
# False	False	False	False
# False	False	False	False
# False	True	True	False
# False	False	False	True
# False	False	False	False

# Count missing values in each column
# print(df.isna().sum())

# Expected result:
# employee      0
# department    1
# salary        1
# experience    1

# Why does this work?
# - isna() converts missing-value checks into True/False.
# - In Pandas, True behaves like 1 and False like 0 in a sum.
# - .sum() therefore counts missing values in each column.
# Count all missing cells
# print(df.isna().sum().sum())

# Expected result:
# 3
# The first .sum() counts missing values by column; the second adds those column totals.

# Check whether any values are missing
# print(df.isna().any())
# This tells you which columns contain at least one missing value.

# print(df.isna().any().any())
# This returns a single Boolean: True if any cell in the DataFrame is missing.

# Interview distinction: isna() identifies missing values; sum() counts them; any() checks whether at least one exists.

# Calculate missing-value percentages

# Calculate missing-value percentages
# Counts alone can be misleading.
# Three missing values in a dataset of five rows is very different from three missing values in a million rows.
# Calculate the percentage missing in each column:

# missing_pct = df.isna().mean() * 100
# print(missing_pct)

# Expected result:
# Column	Missing percentage
# employee	0%
# department	20%
# salary	20%
# experience	20%

# Why does .mean() work here?
# A Boolean True counts as 1 and False as 0.
# The mean of those values is the proportion of missing cells.

# For example, one missing salary among five employees gives:
# \[
# \frac{1}{5}\times100=20\%
# \]

# This is useful for deciding which columns need attention during data-quality checks.

# Removing missing values with dropna()
# Sometimes removing rows is appropriate.

# For example, if a required field is missing and the record cannot be used for a specific analysis.
# Remove rows containing any missing value
# clean_df = df.dropna()
# With our example, only Amit, Priya, and Vikram remain because Rahul and Sneha each have at least one missing field.
# By default, dropna() removes rows containing one or more missing values.

# Remove rows only when a particular column is missing
# clean_df = df.dropna(subset=["salary"])
# This removes Rahul because his salary is missing. Sneha remains, even though her experience is missing.

# Remove rows when all values are missing
# clean_df = df.dropna(how="all")
# This removes a row only when every value in that row is missing.

# Remove columns containing missing values
# clean_df = df.dropna(axis=1)
# This removes every column that contains at least one missing value.

# Use caution: you could lose useful columns just because a few values are absent.

# Does dropna() modify the original DataFrame?
# Usually, no. Assign the result if you want to keep the change:

# df = df.dropna(subset=["salary"])

# For now, prefer explicit assignment over relying on inplace=True.
# Analyst rule: Never drop missing data automatically.
# First consider how many records would be lost and whether their removal would bias the analysis.

# Filling missing values with fillna()
# Instead of removing records, you can replace missing values.
# Fill with a fixed value

# df["department"] = df["department"].fillna("Unknown")

# This is reasonable if "Unknown" accurately represents an unavailable department.
# But filling missing salaries with zero is usually dangerous:
# Usually a poor choice for missing salaries

# df["salary"] = df["salary"].fillna(0)

# Zero salary now looks like a real observation and can distort average salary calculations.
# Fill numeric values with the mean
  
# mean_salary = df["salary"].mean()
# df["salary"] = df["salary"].fillna(mean_salary)

# Pandas skips missing values when calculating the mean by default.
# In this example, the observed salaries are ₹75,000, ₹65,000, ₹85,000, and ₹70,000, so the mean is ₹73,750.
# Rahul's missing salary would be replaced with ₹73,750.

# Fill with the median

# median_salary = df["salary"].median()
# df["salary"] = df["salary"].fillna(median_salary)

# The median is often more robust than the mean when the observed values contain extreme outliers.
# However, neither mean nor median imputation is automatically correct.
# The choice depends on the distribution, the reason data is missing, and the purpose of the analysis.

# Fill multiple columns differently

# df = df.fillna({
#   "department": "Unknown",
#   "salary": df["salary"].median(),
#   "experience": df["experience"].median()
# })

# This lets you specify a different replacement for each column.

# Forward fill and backward fill

# These methods copy an observed value from a neighboring row.
# They are particularly useful for ordered or time-series data when the business meaning supports carrying a value forward or backward.
# Forward fill: ffill()

# df["department"] = df["department"].ffill()

# A missing department is filled with the last observed department above it.

# Backward fill: bfill()

# df["department"] = df["department"].bfill()

# A missing department is filled with the next observed department below it.
# Warning: These methods are not generally appropriate for employee departments or salaries merely because a value is missing.
# Row order does not necessarily imply a relationship between employees.

# Missing values and Boolean conditions
# Consider:

# df[df["salary"] > 80000]

# If salary is missing, the comparison does not qualify that row as having a salary above ₹80,000.
# It will not appear in the filtered result.
# To select rows with missing salaries explicitly:

# df[df["salary"].isna()]

# To select rows with known salaries:

# df[df["salary"].notna()]

# And to combine conditions:

# df.loc[
#   df["salary"].notna() & (df["salary"] > 80000),
#   ["employee", "salary"]
# ]

# Use parentheses around each condition when combining Pandas Boolean expressions with & or |.

# The critical difference: missing, zero, and empty string

# Value	Meaning
# np.nan	Missing numeric value
# None	Python's null-like value; Pandas often recognizes it as missing
# pd.NA	Pandas missing-value marker
# 0	A real numeric zero
# ""	An empty string
# "Unknown"	Ordinary text, not a missing value by itself

# A CSV file might contain blank cells, "NA", "N/A", or "Unknown".
# Depending on how it is loaded, some may be recognized as missing and others may remain strings.
# You can inspect the actual data before deciding how to clean it.

# SQL connection

# Pandas and SQL use different syntax, but the concepts are similar.

# Task                              Pandas                        SQL
# Detect missing values             df["salary"].isna()           salary IS NULL
# Keep known salaries               df[df["salary"].notna()]      WHERE salary IS NOT NULL
# Fill missing values               .fillna(0)                    COALESCE(salary, 0)
# Remove rows with missing salary   .dropna(subset=["salary"])    WHERE salary IS NOT NULL

# One important distinction: in SQL, use IS NULL rather than = NULL to test for null values.

# Hands-on Practice
# Use this DataFrame for all questions. Run the setup first so each question starts from a consistent dataset.
  
df = pd.DataFrame({
  "employee": ["Amit", "Priya", "Rahul", "Sneha", "Vikram", "Neha"],
  "department": ["IT", "HR", None, "Finance", "HR", "IT"],
  "salary": [75000, 65000, np.nan, 85000, 70000, np.nan],
  "experience": [2, 1, 5, np.nan, 3, 4]
})

# Q1 — Detect missing values
# 1. Display the Boolean DataFrame returned by df.isna().
df.isna()

# 2. Count missing values in each column.
df.isna().sum()

# 3. Count all missing cells in the DataFrame.
df.isna().sum().sum()

# 4. Identify which columns contain at least one missing value.
df.isna().any()

# 5. Calculate the missing percentage for each column.
(df.isna().mean()) * 100

# Q2 — dropna()
# 1. Remove rows containing any missing value and store the result in clean_df.
clean_df = df.copy()
# clean_df = clean_df.dropna()

# 2. Remove only rows with missing salaries.
clean_df = clean_df.dropna(subset=['salary'])

# 3. Remove rows where both salary and experience are missing.
clean_df = clean_df.dropna(subset=['salary', 'experience'], how='all')
print(f'Cleaned DataFrame: \n{clean_df}')

# 4. Explain the difference between dropna() and dropna(subset=["salary"]).
# dropna() removes rows containing any missing value By default, dropna() removes rows containing one or more missing values
# where as dropna(subset=['salary']) removes rows in which the salary column has missing value.

# For question 3, remember that subset with how="all" means all specified columns must be missing.

# Q3 — fillna()
# Starting from the original DataFrame:
# 1. Fill missing departments with "Unknown".
filled = df.copy()
filled['department'] = filled['department'].fillna('Unknown')

# 2. Fill missing salaries with the median salary.
median_salary = filled['salary'].median()
filled['salary'] = filled['salary'].fillna(median_salary)

# 3. Fill missing experience with the mean experience.
mean_experience = filled['experience'].mean()
filled['experience'] = filled['experience'].fillna(mean_experience)

# 4. Store the cleaned result in a new DataFrame called filled_df, keeping df unchanged.
filled_df = filled.loc[:,['employee', 'department', 'salary', 'experience']]
print(f'Filled DataFrame: \n{filled_df}')

# Q4 — Boolean filtering
# Using the original DataFrame:
# 1. Return employees with missing salaries.
emp_with_missing_salaries = df.loc[df['salary'].isna(), :]
print(f'Employees With Missing Salaries: \n{emp_with_missing_salaries}')

# 2. Return employees with known salaries.
emp_without_missing_salaries = df.loc[df['salary'].notna(), :]
print(f'Employees Without Missing Salaries: \n{emp_without_missing_salaries}')

# 3. Return employees whose known salaries exceed ₹80,000.
salary_greater_than_80k = df.loc[df['salary'] > 80000, :]
print(f'Salary Greater Than 80000: \n{salary_greater_than_80k}')

# 4. Return employees whose department is missing.
emp_with_missing_dept = df.loc[df['department'].isna(), :]
print(f'Employees With Missing Department: \n{emp_with_missing_dept}')

# Q5 — Forward and backward fill
# Create a small Series:
s = pd.Series(["IT", None, "HR", None, "Finance"])

# 1. Apply forward fill.
ff = s.ffill()
# print(ff)

# 2. Apply backward fill.
bf = s.bfill()
# print(bf)

# 3. Explain why forward-filling an employee's department could produce incorrect business data.

# Q6 — Mini analyst challenge
# Starting from the original DataFrame, create analysis_df that:
# - Preserves all six employees.
analysis_df = df.copy()

# - Replaces missing departments with "Unknown".
analysis_df['department'] = analysis_df['department'].fillna('Unknown')

# - Adds a Boolean column called salary_missing.
analysis_df['salary_missing'] = analysis_df['salary'].isna()

# - Adds a numeric column called salary_filled using the median of the observed salaries.
median_salary = analysis_df['salary'].median()
analysis_df['salary_filled'] = analysis_df['salary'].fillna(median_salary)

# - Preserves the original salary column, including its missing values.
print(f'Expected Dataframe: \n{analysis_df}')
print(f'DataFrame Shape: \n{analysis_df.shape}')
print(f'DataFrame Columns: \n{analysis_df.columns}')

# This tests whether you can clean data while retaining information about the original data quality.
