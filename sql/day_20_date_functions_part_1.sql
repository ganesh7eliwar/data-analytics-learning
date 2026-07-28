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
