-- LPAD() and RPAD()

-- LPAD()
-- Examples

SELECT
  LPAD('SQL', 8, '*') AS "LPAD"
FROM
  DUAL;

SELECT
  LPAD(125, 6, '0') AS "LPAD"
FROM
  DUAL;

-- RPAD()
-- Examples

SELECT
  RPAD('SQL', 8, '*') AS "RPAD"
FROM
  DUAL;

SELECT
  RPAD('HR', 6, '.') AS "RPAD"
FROM
  DUAL;

-- Longer Stings

SELECT
  LPAD('DATABASE', 4, '*') AS "Longer Strings"
FROM
  DUAL;

SELECT
  RPAD('DATABASE', 4, '*') AS "Longer Srings"
FROM
  DUAL;

-- Real-World Uses

--employee_id's

SELECT
  employee_id,
  LPAD(employee_id, 6, '000') AS "New Employee ID"
FROM
  employees;

-- department names

SELECT
  employee_id,
  RPAD(department_id, 15, ' ') AS "New Department Names"
FROM
  employees;

-- Masking Sensitive Information

SELECT
  LPAD(SUBSTR('9511458745', -4), 10, '*') AS "Masked Number"
FROM
  DUAL;

-- Fixed Width Export files



-- HR Schema Practice
-- Q1 Display: Employee ID, Employee ID padded to 6 digits using leading zeros.

SELECT
  employee_id,
  LPAD(employee_id, 6, '0') AS "New Employee ID"
FROM
  employees;

-- Q2
-- Display: First Name, First Name padded to 15 characters using *.

SELECT
  first_name,
  LPAD(first_name, 15, '*') AS "Padded to 15 Characters"
FROM
  employees;

SELECT
  first_name,
  RPAD(first_name, 15, '*') AS "Padded to 15 Characters"
FROM
  employees;

-- Q3 Using the DUAL table: Convert: HR into: 000HR

SELECT
  LPAD('HR', 5, '0') AS "Modified HR"
FROM
  DUAL;

-- Q4 Using the DUAL table: Convert: SQL into: SQL.....
-- (total length = 8)

SELECT
  RPAD('SQL', 8, '.') AS "New SQL"
FROM
  DUAL;

-- Q5 (Thinking Question) A customer number is: 5489 Your reporting system requires: 00005489 Write the SQL query.

SELECT
  LPAD('5489', 8, '0') AS "Masked Number"
FROM
  DUAL;

-- Done Myself:

SELECT
  employee_id,
  LPAD(SUBSTR(REPLACE(phone_number, '.', ''), -4), 10, '*') AS "Masked Employee Numbers"
FROM
  employees
ORDER BY
  "Masked Employee Numbers";

-- Doubt.
-- Is it the right approch to mask employee Phone Numbers. Will this impact the Database Performance?
