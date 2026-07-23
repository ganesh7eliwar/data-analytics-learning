-- MOD()
-- Example 1

SELECT
  MOD(10,3)
FROM
  DUAL;

-- 10 ÷ 3 = 3 returns 1, Hence remainder 1.

-- Example 2

SELECT
  MOD(20,5)
FROM
  DUAL;

-- returns 0. Because 20 is perfectly divisible by 5.

-- Example 3

SELECT
  MOD(17,4)
FROM
  DUAL;

-- Because 17 = 4 × 4 + 1.

/*
HR Schema Practice
Display: Employee ID, Salary, Salary divided by 1000, Remainder after dividing salary by 1000
*/

SELECT
  employee_id,
  Salary,
  salary / 1000 AS "Salary After 1000 Division",
  MOD(salary, 1000) AS "Remainder After Dividing"
FROM
  employees;

-- HR Schema Practice:
-- Observation: There are 79 employees who have a remainder of > 0 after dividing there salaries by 1000.

-- ABS()
-- Example 1

SELECT
  ABS(-25)
FROM
  DUAL;

-- Example 2

SELECT
  ABS(25)
FROM
  DUAL;

-- Example 3

SELECT
  ABS(0)
FROM
  DUAL;

-- Example 4

SELECT
  ABS(47000 - 50000) AS "Deficit"
FROM
  DUAL;

-- Example 5

SELECT
  ABS(55000 - 50000) AS "Surplus"
FROM
  DUAL;

-- Example 6

SELECT
  ABS(-7)
FROM
  DUAL;

-- Example 7

SELECT
  ABS(7)
FROM
  DUAL;

-- HR Schema Practice.
-- Q1 Display: Employee ID, Salary, MOD(salary,1000)

SELECT
  employee_id,
  salary,
  MOD(salary, 1000)
FROM
  employees;

-- Q2 Find employees whose salary is an exact multiple of 1000.

SELECT
  *
FROM
  employees
WHERE
  MOD(salary, 1000) = 0;

-- Q3 Display: Employee ID, Salary, ABS(salary - 10000)

SELECT
  employee_id,
  salary,
  ABS(salary - 10000)
FROM
  employees;

-- Observation: ABS(salary - 10000) will return difference, both ways whether the salary exceeds or fall short to the 10000 threshold.

-- Q4 Find employees whose salary differs from 10000 by less than 2000.

SELECT
  employees.*, ABS(salary - 10000)
FROM
  employees
WHERE
  ABS(salary - 10000) < 2000;

-- Observation: It also includes salaries that are greater than 10000.


-- Number Fuctions in Single Query!

-- SELECT
--   salary,
--   ROUND(salary / 1000, 2) AS "Rounded Salary",
--   ABS(salary) AS "Absolute Salary",
--   MOD(salary, 1000) AS "Remainder After Dividing",
--   CEIL(salary / 1000) AS "Ceiled Salary",
--   FLOOR(salary / 1000) AS "Floored Salary",
--   TRUNC(salary / 1000) AS "Trunced Salary",
--   ((salary - MOD(salary, 1000)) / 1000) AS "Quotient"
-- FROM
--   employees;