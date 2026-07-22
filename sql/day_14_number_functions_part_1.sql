/*
SQL Number Functions
ROUND()
*/

SELECT
  ROUND(156.49), ROUND(156.50)
FROM
  DUAL;

SELECT
  ROUND(12.3456, 2)
FROM
  DUAL;

SELECT
  ROUND(12.344, 2)
FROM
  DUAL;

SELECT
  ROUND(174, -1)
FROM
  DUAL;

SELECT
  ROUND(176, -1)
FROM
  DUAL;

SELECT
  ROUND(149, -2)
FROM
  DUAL;

SELECT
  ROUND(151, -2)
FROM
  DUAL;

SELECT
  ROUND(176, -2)
FROM
  DUAL;

SELECT
  ROUND(45.5)
FROM
  DUAL;

SELECT
  ROUND(1.23456789, 3)
FROM
  DUAL;

SELECT
  ROUND(1.23456789, 2)
FROM
  DUAL;

SELECT
  ROUND(12.3456789, 1)
FROM
  DUAL;

SELECT
  ROUND(123.3456789)
FROM
  DUAL;

SELECT
  ROUND(1234.56789, -1)
FROM
  DUAL;

SELECT
  ROUND(12345.6789, -2)
FROM
  DUAL;

SELECT
  ROUND(123456.789, -3)
FROM
  DUAL;

-- TRUNC()
-- Example 1

SELECT
  TRUNC(15.6789, 2)
FROM
  DUAL;

-- Example 2

SELECT
  TRUNC(15.6789, 1)
FROM
  DUAL;

-- Example 3

SELECT
  TRUNC(15.6789)
FROM
  DUAL;

-- Example 4
-- Negative values

SELECT
  TRUNC(178, -1)
FROM
  DUAL;

/*
Notice:
It doesn't become 180.
It simply removes the onces digit.
*/

-- Example 5

SELECT
  TRUNC(178, -2)
FROM
  DUAL;

-- Again,
-- Oracle simply removes everything after the hundreds place.

/*
Hands-On Practice:
Using the HR schema, solve these without using Google.
Easy
Q1. Display: employee_id, salary, Salary truncated to 1 decimal place.
*/

SELECT
  employee_id,
  salary,
  TRUNC(salary, 1) AS "Truncated To 1 Decimal Place"
FROM
  employees;

/*
Q2 Display: employee_id, salary, Salary truncated to a whole number
*/

SELECT
  employee_id,
  salary,
  TRUNC(salary) AS "Truncated to Whole Number"
FROM
  employees;

/*
Q3 Display employees whose truncated salary is greater than 5000.
*/

SELECT
  *
FROM
  employees
WHERE
  TRUNC(salary) > 5000;

/*
Medium
Q4 Display: first_name, salary, ROUND(salary, -2), TRUNC(salary, -2) Compare both results side by side.
*/

SELECT
  first_name,
  salary,
  ROUND(salary, -2) AS "Rounded Salary",
  TRUNC(salary, -2) AS "Truncated Salary"
FROM
  employees;

/*
Q5
Display employees whose salary becomes 5000 after truncating to the nearest thousand.
(Hint: Think carefully about TRUNC(salary, -3).)
*/

SELECT
  *
FROM
  employees
WHERE
  TRUNC(salary, -3) = 5000;
