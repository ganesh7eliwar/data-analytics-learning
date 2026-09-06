-- Date Functions - SYSDATE

SELECT
  SYSTIMESTAMP
FROM
  DUAL;

-- HR Schema Practice
-- Q1 Display: Employee ID, First Name, Today's date using SYSDATE

SELECT
  employee_id,
  first_name,
  SYSDATE
FROM
  employees;

-- Q2 Display: Employee ID, Hire Date, Hire Date + 30 days

SELECT
  employee_id,
  hire_date,
  hire_date + 30 AS "One Month After Hiring"
FROM
  employees;

-- Q3 Display: Employee ID, Hire Date, Number of days worked (SYSDATE - hire_date)
-- Order the results by the employees who have worked the longest.

SELECT
  employee_id,
  hire_date,
  ROUND(SYSDATE - hire_date) AS "Number of Days Worked"
FROM
  employees;

-- Q4 Using the DUAL table, display: Today's date, Tomorrow's date, Yesterday's date

SELECT
  SYSDATE AS "Today's Date",
  SYSDATE + 1 AS "Tomorrow's Date",
  SYSDATE - 1 AS "Yesterday's Date"
FROM
  DUAL;

-- Q5 (Thinking Question) Suppose an employee joins today.
-- Write a query that displays the employee's: Joining Date, Confirmation Date (180 days later) using only the DUAL table.

SELECT
  SYSDATE AS "Joining DATE",
  SYSDATE + 180 AS "Confirmation Date"
FROM
  DUAL;

-- Q6 — Display current date with employee data
-- Write a query to display: employee_id, first_name, hire_date, current date

SELECT
  employee_id,
  first_name,
  hire_date,
  SYSDATE AS "Current Date"
FROM
  employees;

-- Q7 — Calculate years since hiring
-- Display: employee_id, first_name, hire_date, current date
-- The query should also calculate approximately how many years the employee has been with the company using SYSDATE.

SELECT
  employee_id,
  first_name,
  hire_date,
  SYSDATE AS "Current Date",
  (SYSDATE - hire_date) / 365 AS "Years with Company"
FROM
  employees;

-- Q8 — Employees hired before today
-- Write a query to display employees whose hire_date is before the current date.
-- Return: employee_id, first_name, hire_date

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  hire_date < SYSDATE;

-- Q9 — Recently hired employees
-- Write a query to find employees who were hired within the last 5 years from today.
-- Return: employee_id, first_name, hire_date
-- Use SYSDATE in your condition.

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  hire_date >= (SYSDATE - 1825);

-- Second Approach:

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  hire_date >= ADD_MONTHS(SYSDATE, - 60);

-- Q10 — Employees with a future hire date
-- Write a query to find employees whose hire_date is after today.
-- Return: employee_id, first_name, hire_date
-- This is mainly to make sure you understand how SYSDATE can be used in a WHERE condition.

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  hire_date > SYSDATE;

-- Q11 — Interview-style challenge ⭐
-- Display: employee_id, first_name, hire_date
-- for employees who have been with the company for more than 15 years as of today.
-- Use SYSDATE.

SELECT
  employee_id,
  first_name,
  hire_date
  -- (SYSDATE - hire_date) / 365 AS "Years with Company"
FROM
  employees
WHERE
  -- (SYSDATE - hire_date) / 365 > 15;
  ADD_MONTHS(hire_date, 180) < SYSDATE;

-- HR Schema Practice — CURRENT_DATE

SELECT
  CURRENT_DATE, SYSDATE
FROM
  Dual;

-- Q1. Display: employee_id, first_name, hire_date, CURRENT_DATE
-- Give the CURRENT_DATE column an appropriate alias.

SELECT
  employee_id,
  first_name,
  hire_date,
  CURRENT_DATE AS "Current Date"
FROM
  employees;

-- Q2. Find all employees whose hire_date is before CURRENT_DATE.
-- Return: employee_id, first_name, hire_date

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  hire_date < CURRENT_DATE;

-- Q3. Find employees hired within the last 10 years relative to CURRENT_DATE.
-- Return: employee_id, first_name, hire_date
-- Use ADD_MONTHS() with CURRENT_DATE.

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  hire_date >= ADD_MONTHS(CURRENT_DATE, -120);

-- Q4. Find employees whose 15-year work anniversary has already passed as of CURRENT_DATE.
-- Return: employee_id, first_name, hire_date

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  ADD_MONTHS(hire_date, 180) < CURRENT_DATE;

-- Q5. ⭐ Display employees who were hired after the current date.
-- Return: employee_id, first_name, hire_date

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  hire_date > CURRENT_DATE;

-- Q6. 🔥 For every employee, display: employee_id, first_name, hire_date, CURRENT_DATE
-- the approximate number of years they've been with the company
-- Use CURRENT_DATE for the calculation.

SELECT
  employee_id,
  first_name,
  hire_date,
  current_date,
  -- (current_date - hire_date) / 365 AS "Year's With Company",
  MONTHS_BETWEEN(current_date, hire_date) / 12 AS "Year's With Company"
FROM
  employees;