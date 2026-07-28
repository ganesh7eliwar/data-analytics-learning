-- HR Schema Practice
-- Q1 Display: Employee ID, Employee ID after removing leading zeros from: 000100 using the DUAL table.

SELECT
  employee_id,
  LTRIM(employee_id) AS "Formatted Employee ID's"
FROM
  employees;

SELECT
  LPAD(employee_id, 6, 0) AS "Formatted Employee ID's",
  LTRIM(LPAD(employee_id, 6, 0), '0') "Removed Zero"
FROM
  employees;

-- Here I didn't Understood the Question. As there are no leading zeros in the employee_id column of the employees table.

-- Q2 Using the DUAL table: Convert ***Oracle to Oracle

SELECT
  LTRIM('***Oracle', '*') AS "Removed *"
FROM
  DUAL;

-- Q3 Using the DUAL table: Convert SQL***** to SQL

SELECT
  RTRIM('SQL*****', '*') AS "Removed *"
FROM
  DUAL;

-- Q4 Predict the output: SELECT LTRIM('000ABC000', '0') FROM dual;

SELECT
  LTRIM('000ABC000', '0') AS "Output Predict"
FROM
  DUAL;

-- Q5 Predict the output: SELECT RTRIM('000ABC000', '0') FROM dual;

SELECT
  RTRIM('000ABC000', '0') AS "Output Predict"
FROM
  DUAL;