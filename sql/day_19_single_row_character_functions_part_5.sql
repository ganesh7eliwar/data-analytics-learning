-- CONCAT() and || (Concatenation Operator)

-- CONCAT() Fuction:

-- example 1

SELECT
  CONCAT('Data', 'Analyst') AS "Profession"
FROM
  DUAL;

-- example 2

SELECT
  CONCAT(first_name, last_name) AS "Full Name"
FROM
  employees;

-- Limitation with CONCAT() Function
-- You can give only two arguments at a time. If you want to give more than two arguments we have to give it in Nested format! Like This:

SELECT
  CONCAT(first_name, CONCAT(' ', last_name)) AS "Full Name"
FROM
  employees;

-- Concatenation Operator (||)

SELECT
  first_name || ' ' || last_name AS "Full Name"
FROM
  employees;

-- Multiple Concatenation

SELECT
  first_name || ' works as ' || job_id AS "Profession"
FROM
  employees;

-- Concatenating Numbers

SELECT
  'Employee ID: ' || employee_id AS "Employee ID"
FROM
  employees;

-- Real-World Uses
-- Full Name

SELECT
  first_name || ' ' || last_name AS "Full Name"
FROM
  employees;

-- Employee Details

SELECT
  employee_id || ' - ' || first_name AS "Employee ID and First Name"
FROM
  employees
ORDER BY
  "Employee ID and First Name";

-- Email Generation

SELECT
  LOWER(first_name) || '.' || LOWER(last_name) || '@company.com' AS "Generated Email ID"
FROM
  employees
ORDER BY
  "Generated Email ID";

-- Report Messages

SELECT
  'Department: ' || department_id AS "Department ID"
FROM
  employees;

-- HR Schema Practice
-- Q1 Display: Employee ID, First Name Last Name Full Name using CONCAT().

SELECT
  employee_id,
  first_name,
  last_name,
  CONCAT(first_name, CONCAT(' ', last_name)) AS "Full Name"
FROM
  employees;

-- Q2 Display: Full Name using the || operator.

SELECT
  first_name || ' ' || last_name AS "Full Name"
FROM
  employees;

-- Q3 Display: Employee 100 - Steven using: Employee ID First Name

SELECT
  employee_id || ' - ' || first_name AS "Employee ID and First Name"
FROM
  employees;

-- Q4 Display: Steven works as AD_PRES using: First Name Job ID

SELECT
  first_name || ' works as ' || job_id AS "First Name and Job ID"
FROM
  employees
ORDER BY
  employee_id;

-- Q5 (Thinking Question) Create the following format: Steven King (AD_PRES) using: First Name Last Name Job ID

SELECT
  first_name || ' ' || last_name ||' (' || job_id || ')' AS "First Name and Job ID"
FROM
  employees
ORDER BY
  employee_id;
