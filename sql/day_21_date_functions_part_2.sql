-- ADD_MONTHS()
-- MONTHS_BETWEEN()
-- LAST_DAY()

-- HR Schema Practice
-- Q8. Display: Employee ID, Hire Date, First Work Anniversary

SELECT
  employee_id,
  hire_date,
  ADD_MONTHS(hire_date, 1) AS "First Work Anniversary"
FROM
  employees;

-- Q9. Display: Employee ID, Hire Date, Number of completed months the employee has worked.
-- (Hint: Use TRUNC().)

SELECT
  employee_id,
  hire_date,
  TRUNC(MONTHS_BETWEEN(SYSDATE, hire_date) / 12) AS "Completed Months"
FROM
  employees;

-- HR Schema Practice — ADD_MONTHS()

-- Q1 — Six months after joining
-- Display: employee_id, first_name, hire_date, date exactly 6 months after their hire date
-- Alias the calculated column as "Six Month Date".

SELECT
  employee_id,
  first_name,
  hire_date,
  ADD_MONTHS(hire_date, 6) AS "Six Month Date"
FROM
  employees;

-- Q2 — One-year anniversary
-- Display: employee_id, first_name, hire_date, their one-year work anniversary
-- Use ADD_MONTHS().

SELECT
  employee_id,
  first_name,
  hire_date,
  ADD_MONTHS(hire_date, 12) AS "One-Year Work Anniversary"
FROM
  employees;

-- Q3 — Five-year anniversary
-- Display: employee_id, first_name, hire_date, their five-year work anniversary

SELECT
  employee_id,
  first_name,
  hire_date,
  ADD_MONTHS(hire_date, 60) AS "Five-Year Work Anniversary"
FROM
  employees;

-- Q4 — Employees whose 10-year anniversary is in the past
-- Find employees whose 10-year work anniversary has already occurred as of today.
-- Return: employee_id, first_name, hire_date
-- Use: ADD_MONTHS(), SYSDATE

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  ADD_MONTHS(hire_date, 120) < SYSDATE;

-- Q5 — Employees whose 10-year anniversary is still in the future
-- Find employees whose 10-year work anniversary has not yet occurred as of today.
-- Return: employee_id, first_name, hire_date

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  ADD_MONTHS(hire_date, 240) >  SYSDATE;

-- Q6 — ⭐ Salary-review scenario
-- Assume that every employee gets a salary review 6 months after joining.
-- Display: employee_id, first_name, hire_date, salary-review date
-- Then display only employees whose 6-month review date has already passed.

SELECT
  employee_id,
  first_name,
  hire_date,
  ADD_MONTHS(hire_date, 6) AS "Salary Review Date"
FROM
  employees;

-- Q7 — 🔥 Interview-style challenge
-- Assume employees become eligible for a hypothetical benefit after 3 years of employment.
-- Find employees who are already eligible as of today.
-- Return: employee_id, first_name, hire_date, eligibility date
-- Use ADD_MONTHS() rather than dividing days by 365.

SELECT
  -- COUNT(*) AS "Eligible Employees"
  employee_id,
  first_name,
  hire_date,
  ADD_MONTHS(hire_date, 36) AS "Eligibility Date"
FROM
  employees
WHERE
  ADD_MONTHS(hire_date, 36) < SYSDATE;

-- Q8 — Negative months
-- Display: employee_id, first_name, hire_date, the date 3 months before their hire date
-- This is specifically to practice using a negative second argument.

SELECT
  employee_id,
  first_name,
  hire_date,
  ADD_MONTHS(hire_date, -3) AS "Three Months Before Hire Date"
FROM
  employees;

-- Q9 — Combined scenario
-- Find employees whose 5-year anniversary falls within the next 12 months.
-- Return: employee_id, first_name, hire_date, five-year anniversary
-- You'll need to compare the calculated anniversary against today's date and a date 12 months from today.

SELECT
  employee_id,
  first_name,
  hire_date,
  ADD_MONTHS(hire_date, 60) AS "Five-Year Anniversary"
FROM
  employees
WHERE
  ADD_MONTHS(hire_date, 60) BETWEEN SYSDATE AND ADD_MONTHS(SYSDATE, 12);

-- Q10 — ⭐ Final challenge
-- Find employees whose 10-year anniversary falls between today and 5 years from today.
-- Return: employee_id, first_name, hire_date, 10-year anniversary
-- Use ADD_MONTHS() for both the anniversary and the date boundaries.

SELECT
  employee_id,
  first_name,
  hire_date,
  ADD_MONTHS(hire_date, 120) AS "Ten-Year Anniversary"
FROM
  employees
WHERE
  ADD_MONTHS(hire_date, 120) BETWEEN SYSDATE AND ADD_MONTHS(SYSDATE, 60);

-- HR Schema Practice — MONTHS_BETWEEN()

-- Q1 — Months of service
-- Display: employee_id, first_name, hire_date, number of months between their hire_date and today
-- Use SYSDATE.

SELECT
  employee_id,
  first_name,
  hire_date,
  MONTHS_BETWEEN(SYSDATE, HIRE_DATE) AS "Months With Company"
FROM
  employees;

-- Q2 — Years of service
-- Display: employee_id, first_name, hire_date, approximate years of service
-- Calculate the years using MONTHS_BETWEEN() rather than dividing days by 365.

SELECT
  employee_id,
  first_name,
  hire_date,
  MONTHS_BETWEEN(SYSDATE, hire_date) / 12 AS "Approx. Years with Company"
FROM
  employees;

-- Q3 — Employees with more than 120 months of service
-- Find employees who have completed more than 120 months of service.
-- Return: employee_id, first_name, hire_date
-- Use MONTHS_BETWEEN() in the WHERE clause.

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  MONTHS_BETWEEN(SYSDATE, hire_date) > 120;

-- Q4 — Employees with less than 60 months of service
-- Find employees whose service duration is less than 60 months as of today.
-- Return: employee_id, first_name, hire_date.

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  MONTHS_BETWEEN(SYSDATE, hire_date) < 60;

-- Q5 — ⭐ Exact 5-year service group
-- Find employees whose service duration is at least 60 months but less than 72 months.
-- Return: employee_id, first_name, hire_date, months of service

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  MONTHS_BETWEEN(SYSDATE, hire_date) >= 60 and MONTHS_BETWEEN(SYSDATE, hire_date) < 72;

-- Q6 — Reverse the dates
-- For one of your queries above, deliberately reverse the arguments: MONTHS_BETWEEN(hire_date, SYSDATE)
-- instead of: MONTHS_BETWEEN(SYSDATE, hire_date)
-- Use this in a query that displays: employee_id, first_name, hire_date, the resulting months value
-- This is specifically to observe and understand the effect of argument order.

SELECT
  employee_id,
  first_name,
  hire_date,
  MONTHS_BETWEEN(hire_date, SYSDATE)
FROM
  employees;

-- Q7 — 🔥 Interview challenge
-- Find employees who have completed more than 10 years but less than 15 years of service.
-- Return: employee_id, first_name, hire_date, years of service
-- Use MONTHS_BETWEEN().

SELECT
  employee_id,
  first_name,
  hire_date,
  MONTHS_BETWEEN(SYSDATE, hire_date) AS "Months of Service"
FROM
  employees
WHERE
  MONTHS_BETWEEN(SYSDATE, hire_date) > 120 and MONTHS_BETWEEN(SYSDATE, hire_date) < 180;

-- Q8 — Practical analytical scenario
-- Display all employees and classify their service duration using MONTHS_BETWEEN():
-- < 60 months       → 'Less than 5 Years'
-- 60–119 months     → '5–9 Years'
-- 120–179 months    → '10–14 Years'
-- 180+ months       → '15+ Years'
-- Return: employee_id, first_name, hire_date, service classification
-- Hint: This will require the CASE logic you've already learned.

SELECT
  employee_id,
  first_name,
  hire_date,
  CASE
    WHEN MONTHS_BETWEEN(SYSDATE, hire_date) >= 180 THEN '15+ Years'
    WHEN MONTHS_BETWEEN(SYSDATE, hire_date) BETWEEN 120 AND 179 THEN '10-14 Years'
    WHEN MONTHS_BETWEEN(SYSDATE, hire_date) BETWEEN 60 AND 119 THEN '5-9 Years'
    ELSE 'Less than 5 Years'
  END AS "Service Classification"
FROM
  employees;

-- Q9 — ⭐ Find the most experienced employees
-- Find the 5 employees with the greatest number of months of service.
-- Return: employee_id, first_name, hire_date, months of service
-- Sort from the greatest service duration to the lowest.

SELECT
  employee_id,
  first_name,
  hire_date,
  MONTHS_BETWEEN(SYSDATE, hire_date) AS "Months of Service"
FROM
  employees
ORDER BY
  MONTHS_BETWEEN(SYSDATE, hire_date) DESC
FETCH
  FIRST 5 ROWS ONLY;

-- Q10 — 🔥 Business-style challenge
-- Find employees whose service duration is between 7 and 12 years, inclusive.
-- Return: employee_id, first_name, hire_date, years of service
-- Use MONTHS_BETWEEN() and make sure your boundary logic is correct.

SELECT
  employee_id,
  first_name,
  hire_date,
  MONTHS_BETWEEN(SYSDATE, hire_date) / 12 AS "Years of Service"
FROM
  employees
WHERE
  MONTHS_BETWEEN(SYSDATE, hire_date) >= 84 and MONTHS_BETWEEN(SYSDATE, hire_date) <= 144;

-- HR Schema Practice — LAST_DAY()

-- Use the employees table.
-- Q1 — Last day of hire month
-- Display: employee_id, first_name, hire_date, the last day of the month in which the employee was hired

SELECT
  employee_id,
  first_name,
  hire_date,
  LAST_DAY(hire_date) AS "Last Day of Hire Month"
FROM
  employees;

-- Q2 — Last day of current month
-- Display: employee_id, first_name, hire_date, the last day of the current month
-- Use SYSDATE with LAST_DAY().

SELECT
  employee_id,
  first_name,
  hire_date,
  LAST_DAY(SYSDATE) AS "Last Day of Current Month"
FROM
  employees;

-- Q3 — Employees hired on the last day of their month
-- Find employees whose hire_date falls on the last calendar day of their hire month.
-- Return: employee_id, first_name, hire_date
-- Hint: Compare hire_date with LAST_DAY(hire_date).

SELECT
  employee_id,
  first_name,
  hire_date
  -- LAST_DAY(hire_date) AS "Last Day of Hire Month"
FROM
  employees
WHERE
  hire_date = LAST_DAY(hire_date);

-- Q4 — Employees hired before the last day of their month
-- Find employees whose hire_date is not the last day of their hire month.
-- Return: employee_id, first_name, hire_date

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  hire_date < LAST_DAY(hire_date);

-- Q5 — ⭐ Month-end hiring
-- Find employees who were hired during a month whose last day is before today.
-- Return: employee_id, first_name, hire_date, last day of their hire month.

SELECT
  employee_id,
  first_name,
  hire_date,
  LAST_DAY(hire_date) AS "Last Day of their Hire Month"
FROM
  employees
WHERE
  LAST_DAY(hire_date) < SYSDATE;

-- Q6 — Current month-end
-- Display the current date and the last day of the current month.
-- Return: current date, current month's last day
-- Use only SYSDATE and LAST_DAY().

SELECT
  SYSDATE AS "Current Date",
  LAST_DAY(SYSDATE) AS "Last Day of Current Month"
FROM
  dual;

-- Q7 — 🔥 Employees hired in the month that ends on a specific date
-- Find employees whose hire month ended on: 31-DEC-2005
-- Return: employee_id, first_name, hire_date
-- Important: Use LAST_DAY() rather than checking individual day/month/year components.

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  LAST_DAY(hire_date) = TO_DATE('31-12-2005', 'DD-MM-YYYY');

-- Q8 — ⭐ Interview-style challenge
-- Find employees whose hire month has exactly 31 days.
-- Return: employee_id, first_name, hire_date
-- Hint: Think about what LAST_DAY() can tell you about the number of days in a month.

SELECT
  employee_id,
  first_name,
  hire_date,
  LAST_DAY(hire_date)
FROM
  employees
WHERE
  EXTRACT(DAY FROM LAST_DAY(hire_date)) = 31;

-- Q9 — 🔥 Month-end reporting scenario
-- For every employee, display: employee_id, first_name, hire_date, last day of their hire month, 
-- number of days between their hire_date and the last day of that month
-- For example, if the employee was hired on June 10:
-- hire_date       → 10-JUN
-- last_day        → 30-JUN
-- difference      → 20

SELECT
  employee_id,
  first_name,
  hire_date,
  LAST_DAY(hire_date) AS "Last Day of Their Hire Month",
  LAST_DAY(hire_date) - hire_date AS "Difference"
FROM
  Employees;

-- Q10 — Final challenge
-- Find employees whose hire date was within the final 7 days of their hire month.
-- Return: employee_id, first_name, hire_date, last day of hire month
-- This is a good test of combining: LAST_DAY() + date arithmetic + WHERE

SELECT
  employee_id,
  first_name,
  -- LAST_DAY(hire_date) - 7 AS "A Week Less",
  hire_date,
  LAST_DAY(hire_date)
FROM
  employees
WHERE
  hire_date > LAST_DAY(hire_date) - 7;
