-- Single-Row Character Functions
-- Topics - SUBSTR(), 

-- HR Schema Practice
-- Q1 Display: Employee ID, First Name, First 3 characters of the first name.

SELECT
  employee_id,
  first_name,
  SUBSTR(first_name, 1, 3) AS "First 3 Characters"
FROM
  employees;

-- Q2 Display: Employee ID, Last Name, First 2 characters of the last name.

SELECT
  employee_id,
  last_name,
  SUBSTR(last_name, 1, 2) AS "First 2 Characters"
FROM
  employees;

-- Q3 Display: Employee ID, Email, First 4 characters of the email.

SELECT
  employee_id,
  email,
  SUBSTR(email, 1, 4) AS "First 4 Characters"
FROM
  employees;

-- Q4 Display: Employee ID, First Name, Last 2 characters of the first name.

SELECT
  employee_id,
  first_name,
  SUBSTR(first_name, LENGTH(first_name) - 1) AS "Last 2 Characters"
FROM
  employees;

-- Alternative Solution.

SELECT
  employee_id,
  first_name,
  SUBSTR(first_name, -2) AS "Last 2 Charachers"
FROM
  employees;

-- Q5 Display: Employee ID, Job ID, First 2 characters of the Job ID. Observe what those two characters represent.

SELECT
  employee_id,
  job_id,
  SUBSTR(job_id, 1, 2) AS "Fist 2 Characters"
FROM
  employees;

-- Observation: The first 2 Characters of each Job ID represents the Abbrevations for Departments, 
-- Like: AC for Accounts, FI for Finance, HR for Human Resource, MK for Marketing etc.

-- INSTR()
-- HR Schema Practice

-- Q1 Display: Employee ID, Email, Position of the letter 'A' in the email.

SELECT
  employee_id,
  email,
  INSTR(email, 'A') AS "Postion of Letter A"
FROM
  employees;

-- Q2 Display: Employee ID, Job ID, Position of the underscore (_).

SELECT
  employee_id,
  job_id,
  INSTR(job_id, '_') AS "Position of Character _"
FROM
  employees;

-- Q3 Display: Employee ID, First Name, Position of the letter 'e'.

SELECT
  employee_id,
  first_name,
  INSTR(first_name, 'e') AS "Position of e"
FROM
  employees;

-- Observation: If the letter e is present in first name it returns the number of position where e is placed.
-- Oherwise it returns 0 if the letter is not present.

-- 4 Display: Employee ID, Email, First 3 characters of the email. This time, instead of writing: SUBSTR(email,1,3)
-- write: SUBSTR(email,1,INSTR(email,'A'))

SELECT
  employee_id,
  email,
  SUBSTR(email, 1, INSTR(email, 'A')) AS "First 3 Letters with Variation"
FROM
  employees;

-- Observation: With this approach first SQL will process the INSTR within SUBSTR(). INSTR() will return the position of the letter 'A' at the first occurance,
-- if it is not present in the given string it returns 0. After that SUBSTR() will extract the string within the email. If the number is > 0 SUBSTR() will
-- extract till that number if the number is 0 it will return null. Because 0 comes before 1 in the number line and SUBSTR() doesn't process Data right to left
-- it processes it left to right. That's we get null values in the result set.

-- Q5 (Most Important)
-- Suppose every employee email looked like:
-- SKING@company.com
-- Write a query to extract only:
-- SKING
-- Hint:
-- Use both:
-- SUBSTR()
-- INSTR()

SELECT
  SUBSTR(email, 1, INSTR(email, '@') - 1) AS "User Name"
FROM
  employees;
