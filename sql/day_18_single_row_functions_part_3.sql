-- TRIM()

-- HR Schema Practice
-- Q1 Display: Employee ID, First Name, First Name after applying TRIM(). Observe whether anything changes.

SELECT
  employee_id,
  first_name,
  TRIM(first_name) AS "First Name after TRIM"
FROM
  employees;

-- Validation:

SELECT
  employee_id,
  first_name,
  TRIM(first_name) AS "First Name after TRIM"
FROM
  employees
WHERE
  first_name <> TRIM(first_name);

-- Observation: The first_name column in the Employees table is already is standardized no names has any unwanted characters, spaces at the beginning
-- or at the end.

-- Q2. Using the DUAL table, remove spaces: '   Data Analyst   '

SELECT
  TRIM('   Data Analyst   ') AS "Trimmed"
FROM
  DUAL;

-- Q3. Using the DUAL table, remove hyphens: '---SQL---'

SELECT
  TRIM('-' FROM '---SQL---') AS "Trimmed"
FROM
  DUAL;

-- Q4 Predict the Output.

SELECT
  TRIM('  Oracle SQL  ')
FROM
  DUAL;

-- Q5 Predict the output.

SELECT
  TRIM('*' FROM '***DATA***')
FROM
  DUAL;

-- REPLACE()
-- Example 1

SELECT
  REPLACE('DATABASE', 'DATA', 'BIG') AS "After Replacement"
FROM
  DUAL;

-- Example - 2

SELECT
  REPLACE('Data Analyst', ' ', '_') AS "After Replacement"
FROM
  DUAL;

-- Example - 3

SELECT
  REPLACE('123-456-7890', '-', '')
FROM
  DUAL;

-- Example 4

SELECT
  REPLACE('PRD_1001', '_', '-')
FROM
  DUAL;

-- Example 5

SELECT
  REPLACE
  (
    'SQL is easy', 'easy', 'Powerful'
  )
FROM
  DUAL;

-- HR Schema Practice
-- Q1 Display: Employee ID, Job ID, Replace the underscore (_) with a hyphen (-).

SELECT
  employee_id,
  job_id,
  REPLACE(job_id, '_', '-') AS "Replaced with -"
FROM
  employees;

-- Q2 Display: Employee ID, Email, Replace every occurrence of the letter 'A' with '@'. (Observe the output carefully.)

SELECT
  employee_id,
  email,
  REPLACE(email, 'A', '@') AS "Replaced with @"
FROM
  employees;

-- Verification:

SELECT
  employee_id,
  email,
  REPLACE(email, 'A', '@') AS "Replaced with @"
FROM
  employees
WHERE
  email LIKE '%A%';

SELECT
  employee_id,
  email,
  REPLACE(email, 'A', '@') AS "Replaced with @"
FROM
  employees
WHERE
  INSTR(email, 'A') <> 0;

-- Observation: The REPLACE() function will replace all the occurances of the letter 'A' with the Special Character '@' in the email column.
-- If 'A' in not present in the string it doesn't do anything.

-- Q3 Using the DUAL table: Convert Data_Analyst to Data Analyst

SELECT
  REPLACE('Data_Analyst', '_', ' ') AS "Data Analyst"
FROM
  DUAL;

-- Q4 Using the DUAL table: Remove all hyphens from 123-456-7890

SELECT
  REPLACE('123-456-7890', '-', '') AS "Phone Number"
FROM
  DUAL;

-- Q5 (Thinking Question) Suppose your customer IDs are stored like: CUST-1001 Your application requires: CUST1001 Write the SQL query.

SELECT
  REPLACE('CUST-1001', '-', '') AS "Customer IDs"
FROM
  DUAL;
