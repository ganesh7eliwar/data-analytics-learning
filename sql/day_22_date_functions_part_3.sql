-- HR Schema Practice — NEXT_DAY()

-- Q1 — Next Monday after joining
-- Display: employee_id, first_name, hire_date, next Monday after their hire date

SELECT 
  employee_id, 
  first_name, 
  hire_date, 
  NEXT_DAY(hire_date, 'MONDAY') AS next_monday_after_hire
FROM
  employees;

-- Q2 — Next Friday after joining
-- Display: employee_id, first_name, hire_date, next Friday after their hire date

SELECT
  employee_id, 
  first_name, 
  hire_date, 
  NEXT_DAY(hire_date, 'FRIDAY') AS next_friday_after_hire
FROM
  employees;

-- Q3 — Next Sunday after joining
-- Display: employee_id, first_name, hire_date, next Sunday after their hire date

SELECT
  employee_id, 
  first_name, 
  hire_date, 
  NEXT_DAY(hire_date, 'SUNDAY') AS next_sunday_after_hire
FROM
  employees;

-- Q4 — Compare different weekdays
-- For every employee, display: employee_id, first_name, hire_date, next Monday, next Friday
-- You'll use NEXT_DAY() twice.

SELECT
  employee_id, 
  first_name, 
  hire_date, 
  NEXT_DAY(hire_date, 'MONDAY') AS next_monday_after_hire,
  NEXT_DAY(hire_date, 'FRIDAY') AS next_friday_after_hire
FROM
  employees;

-- Q5 — ⭐ Employees whose next Monday falls within 7 days
-- Find employees for whom the next Monday after their hire date was within 7 days of their hire date.
-- Return: employee_id, first_name, hire_date, next Monday
-- Hint: You'll need date subtraction.

SELECT
  employee_id,
  first_name,
  hire_date,
  NEXT_DAY(hire_date, 'MONDAY') AS next_monday_after_hire
FROM
  employees
WHERE
  NEXT_DAY(hire_date, 'MONDAY') - hire_date <= 7;

-- Q6 — 🔥 Practical scenario
-- Assume an employee's orientation is scheduled for the next Monday after their joining date.
-- Display: employee_id, first_name, hire_date, orientation date
-- Use: NEXT_DAY(hire_date, 'MONDAY')

SELECT
  employee_id,
  first_name,
  hire_date,
  NEXT_DAY(hire_date, 'MONDAY') AS "Orientation Date"
FROM
  employees;

-- Q7 — ⭐ Current-date scenario
-- Display: today's date, the next Monday from today, the next Friday from today
-- Use SYSDATE and NEXT_DAY().
-- You don't need the employees table for this one; use DUAL.

SELECT
  SYSDATE AS todays_date,
  NEXT_DAY(SYSDATE, 'MONDAY') AS next_monday_from_today,
  NEXT_DAY(SYSDATE, 'FRIDAY') AS next_friday_from_today
FROM
  dual;

-- Q8 — 🔥 Interview-style challenge
-- Find employees whose next Friday after their hire date falls within the first 7 days after joining.
-- Return: employee_id, first_name, hire_date, next Friday

SELECT
  employee_id,
  first_name,
  hire_date,
  NEXT_DAY(hire_date, 'FRIDAY') AS next_friday_after_hiring
FROM
  employees
WHERE
  NEXT_DAY(hire_date, 'FRIDAY') <= hire_date + 7;

-- Q9 — Understand the "next" behavior
-- Find employees whose hire_date itself was a Monday.
-- Return: employee_id, first_name, hire_date, next Monday after hire date
-- This is specifically to verify that NEXT_DAY() returns the following Monday, even when the hire date is already Monday.

SELECT
  employee_id,
  first_name,
  hire_date,
  NEXT_DAY(hire_date - 1, 'MONDAY') AS next_monday_after_hire
FROM
  employees
WHERE
  NEXT_DAY(hire_date - 1, 'MONDAY') = hire_date;

-- Q10 — Final challenge ⭐
-- For every employee, display: employee_id, first_name, hire_date, next Monday, number of days from their hire date to that next Monday
-- This combines: NEXT_DAY() + date subtraction

SELECT
  employee_id,
  first_name,
  hire_date,
  NEXT_DAY(hire_date, 'MONDAY') AS next_monday_after_hire,
  NEXT_DAY(hire_date, 'MONDAY') - hire_date AS days_until_next_monday
FROM
  employees;

-- Date Functions — TRUNC() and ROUND()

-- Q1 — First day of hire month
-- Display: employee_id, first_name, hire_date, first day of their hire month
-- Use: TRUNC(hire_date, 'MM')

SELECT
  employee_id,
  first_name,
  hire_date,
  TRUNC(hire_date, 'MM') AS "First Day of Their Hire Month"
FROM
  employees;

-- Q2 — First day of hire year
-- Display: employee_id, first_name, hire_date, first day of the year in which they were hired
-- Use: TRUNC(hire_date, 'YYYY')

SELECT
  employee_id,
  first_name,
  hire_date,
  TRUNC(hire_date, 'YYYY') AS "First Day of The Year"
FROM
  employees;

-- Q3 — Current month's first day
-- Display: today's date, first day of the current month
-- Use SYSDATE and TRUNC().
-- You don't need the employees table; use DUAL.

SELECT
  SYSDATE AS "Current Date",
  TRUNC(SYSDATE, 'MM') AS "Current Months First Day"
FROM
  DUAL;

-- Q4 — Current year's first day
-- Display: today's date, first day of the current year
-- Use: TRUNC(SYSDATE, 'YYYY')

SELECT
  SYSDATE AS "Current Date",
  TRUNC(SYSDATE, 'YYYY') AS "First Day of the Current Year"
FROM
  DUAL;

-- Q5 — ⭐ Employees hired in the current month
-- Find employees whose hire_date falls within the current calendar month.
-- Return: employee_id, first_name, hire_date
-- Hint: Think about the first day of the current month and the first day of the next month.

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  -- hire_date >= TRUNC(SYSDATE, 'MM') AND hire_date < TRUNC(ADD_MONTHS(SYSDATE, 1), 'MM');
  hire_date BETWEEN TRUNC(SYSDATE, 'MM') AND LAST_DAY(SYSDATE);

-- Q6 — 🔥 Employees hired in the current year
-- Find employees whose hire_date falls within the current calendar year.
-- Return: employee_id, first_name, hire_date
-- Use TRUNC() rather than extracting the year components.

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  hire_date >= TRUNC(SYSDATE, 'YYYY') AND hire_date < ADD_MONTHS(TRUNC(SYSDATE, 'YYYY'), 12);

-- Q7 — ⭐ Compare hire dates at month level
-- Display: employee_id, first_name, hire_date, first day of hire month
-- Then sort employees by the first day of their hire month, oldest month first.

SELECT
  employee_id,
  first_name,
  hire_date,
  TRUNC(hire_date, 'MM') AS first_day_of_hire_month
FROM
  employees
ORDER BY
  first_day_of_hire_month;

-- Q8 — 🔥 Interview-style challenge
-- Find employees who were hired in the same month and year as a particular employee.
-- Use employee:
-- employee_id = 100
-- Return: employee_id, first_name, hire_date
-- Important: Compare the month and year using TRUNC(), not separate MONTH and YEAR extraction.

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  TRUNC(hire_date, 'MM') = (SELECT TRUNC(hire_date, 'MM') FROM employees WHERE employee_id = 100);

-- Q9 — TRUNC() and time
-- Display: employee_id, first_name, hire_date, TRUNC(hire_date) as another column
-- The purpose is to observe what happens when TRUNC() is used without a format model.

SELECT
  employee_id,
  first_name,
  hire_date,
  TRUNC(hire_date) AS "Truncated Hire Date"
FROM
  employees;

-- Q10 — ⭐ Final TRUNC() challenge
-- Find employees whose hire date falls in the same calendar year as employee 100.
-- Return: employee_id, first_name, hire_date
-- Use TRUNC() for the comparison.

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  TRUNC(hire_date, 'YYYY') = (SELECT TRUNC(hire_date, 'YYYY') FROM employees WHERE employee_id = 100);

-- HR Schema Practice — ROUND()

-- Q1 — Round hire date to month
-- Display: employee_id, first_name, hire_date, ROUND(hire_date, 'MM')

SELECT
  employee_id,
  first_name,
  hire_date,
  ROUND(hire_date, 'MM') AS "Rounded Hire Date to Month"
FROM
  employees;

-- Q2 — Compare TRUNC() and ROUND()
-- Display: employee_id, first_name, hire_date, first day of hire month using TRUNC(), rounded hire month using ROUND()
-- This is specifically to observe the difference.

SELECT
  employee_id,
  first_name,
  hire_date,
  TRUNC(hire_date, 'MM') AS "First Day of the Hiring Month",
  ROUND(hire_date, 'MM') AS "Rounded Hire Date to Month"
FROM
  employees;

-- Q3 — Round hire date to year
-- Display: employee_id, first_name, hire_date, rounded hire date to the nearest year
-- Use: ROUND(hire_date, 'YYYY')

SELECT
  employee_id,
  first_name,
  hire_date,
  ROUND(hire_date, 'YYYY') AS "Rounded Hire Date to Year"
FROM
  employees;

-- Q4 — Find employees whose month rounds forward
-- Find employees whose hire date causes: ROUND(hire_date, 'MM')
-- to produce the first day of the following month.
-- Return: employee_id, first_name, hire_date, rounded month
-- Hint: Think about the day of the month.

SELECT
  employee_id,
  first_name,
  hire_date,
  ROUND(hire_date, 'MM') AS "Rounded Month"
FROM
  employees
WHERE
  ROUND(hire_date, 'MM') = TRUNC(ADD_MONTHS(hire_date, 1), 'MM');

-- Q5 — ⭐ Find employees whose month rounds backward
-- Find employees whose hire date rounds to the first day of their current month.
-- Return: employee_id, first_name, hire_date, rounded month.

SELECT
  employee_id,
  first_name,
  hire_date,
  ROUND(hire_date, 'MM') AS "Rounded Month"
FROM
  employees
WHERE
  ROUND(hire_date, 'MM') <> TRUNC(ADD_MONTHS(hire_date, 1), 'MM');
  -- ROUND(hire_date, 'MM') = TRUNC(hire_date, 'MM');

-- Q6 — 🔥 Compare month rounding
-- Display: employee_id, first_name, hire_date, TRUNC(hire_date, 'MM'), ROUND(hire_date, 'MM')
-- Then sort by hire_date.
-- The purpose is to clearly observe when the two results differ.

SELECT
  employee_id,
  first_name,
  hire_date,
  TRUNC(hire_date, 'MM') AS "Truncated Hire Date",
  ROUND(hire_date, 'MM') AS "Rounded Hire Date"
FROM
  employees;

-- Q7 — Find employees whose year rounds forward
-- Find employees whose:
-- ROUND(hire_date, 'YYYY')
-- is the first day of the following year.
-- Return: employee_id, first_name, hire_date, rounded year

SELECT
  employee_id,
  first_name,
  hire_date,
  ROUND(hire_date, 'YYYY') AS "Rounded Year"
FROM
  employees
WHERE
  ROUND(hire_date, 'YYYY') = ADD_MONTHS(TRUNC(hire_date, 'YYYY'), 12);

-- Q8 — ⭐ Current date
-- Using DUAL, display: SYSDATE, TRUNC(SYSDATE, 'MM'), ROUND(SYSDATE, 'MM')
-- This lets you compare today's date at the month level.

SELECT
  SYSDATE,
  TRUNC(SYSDATE, 'MM') AS "Truncated Current Date",
  ROUND(SYSDATE, 'MM') AS "ROUNDED Current Date"
FROM
  DUAL;

-- Q9 — 🔥 Interview-style comparison
-- Find employees for whom:
-- TRUNC(hire_date, 'MM') <> ROUND(hire_date, 'MM')
-- Return: employee_id, first_name, hire_date, truncated month, rounded month
-- Think carefully about what this condition means.

SELECT
  employee_id,
  first_name,
  hire_date,
  TRUNC(hire_date, 'MM') AS "Truncated Hire Date",
  ROUND(hire_date, 'MM') AS "Rounded Hire Date"
FROM
  employees
WHERE
  TRUNC(hire_date, 'MM') <> ROUND(hire_date, 'MM');

-- Q10 — ⭐ Final challenge
-- For every employee,
-- display: employee_id, first_name, hire_date, TRUNC(hire_date, 'YYYY') as the beginning of their hire year, ROUND(hire_date, 'YYYY') as the rounded year
-- Then sort by hire_date.
-- This will give you a direct visual comparison of year-level truncation versus year-level rounding.

SELECT
  employee_id,
  first_name,
  hire_date,
  TRUNC(hire_date, 'YYYY') AS "Truncated Hire Date by Year",
  ROUND(hire_date, 'YYYY') AS "Rounded Hire Date by Year"
FROM
  employees
ORDER BY
  hire_date;
