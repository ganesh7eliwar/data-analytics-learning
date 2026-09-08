-- TO_CHAR()

-- Q1 — Basic date formatting
-- Display: employee_id, first_name, hire_date, hire date formatted as DD-MON-YYYY
-- Use: TO_CHAR(hire_date, 'DD-MON-YYYY')

SELECT
  employee_id,
  first_name,
  hire_date,
  TO_CHAR(hire_date, 'DD-MON-YYYY') AS formatted_hire_date
FROM
  employees;

-- Q2 — Different date format
-- Display: employee_id, first_name, hire date in the format: DD/MM/YYYY

SELECT
  employee_id,
  first_name,
  TO_CHAR(hire_date, 'DD/MM/YYYY') AS "Formatted Hire Date"
FROM
  employees;

-- Q3 — Month number
-- Display: employee_id, first_name, hire_date, month number of their hire date
-- Use: TO_CHAR(hire_date, 'MM')

SELECT
  employee_id,
  first_name,
  hire_date,
  TO_CHAR(hire_date, 'MM') AS "Month Number of Hire Date"
FROM
  employees;

-- Q4 — Month name
-- Display: employee_id, first_name, hire_date, full month name of their hire date
-- Use: TO_CHAR(hire_date, 'MONTH')

SELECT
  employee_id,
  first_name,
  hire_date,
  TO_CHAR(hire_date, 'MONTH') As "Full Month Name of Hire Date"
FROM
  employees;

-- Q5 — ⭐ Year of hiring
-- Display: employee_id, first_name, hire_date, four-digit year in which they were hired
-- Use: TO_CHAR(hire_date, 'YYYY')

SELECT
  employee_id,
  first_name,
  hire_date,
  TO_CHAR(hire_date, 'YYYY') AS "Four-Digit Year of Hire Date"
FROM
  employees;

-- Q6 — Day of week
-- Display: employee_id, first_name, hire_date, weekday on which they were hired
-- Use: TO_CHAR(hire_date, 'DAY')

SELECT
  employee_id,
  first_name,
  hire_date,
  TO_CHAR(hire_date, 'DAY') AS "Weekday of Hire Date"
FROM
  employees;

-- Q7 — 🔥 Combined format
-- Display: employee_id, first_name, hire_date
-- and create a formatted column like: Tuesday, 17 June 2003
-- Use TO_CHAR() with an appropriate format model.

SELECT
  employee_id,
  first_name,
  hire_date,
  TRIM(TO_CHAR(hire_date, 'DAY')) ||', '|| TO_CHAR(hire_date, 'DD') ||' '|| TRIM(TO_CHAR(hire_date, 'MONTH')) ||' '|| TO_CHAR(hire_date, 'YYYY') AS "Hire Date"
FROM
  employees;

-- Q8 — ⭐ Month + Year
-- Display: employee_id, first_name, hire_date, month and year of hiring in this format: June 2003

SELECT
  employee_id,
  first_name,
  hire_date,
  TRIM(TO_CHAR(hire_date, 'MONTH')) ||' '|| TO_CHAR(hire_date, 'YYYY') AS "Month and Year of Hire Date"
FROM
  employees;

-- Q9 — 🔥 Reporting scenario
-- Create a report showing: employee_id, first_name, hire_date, abbreviated month, four-digit year, abbreviated weekday
-- For example: 103 | Alexander | 03-JUN-2006 | JUN | 2006 | SAT
-- Use three separate TO_CHAR() expressions.

SELECT
  employee_id,
  first_name,
  hire_date,
  TO_CHAR(hire_date, 'MON') AS "Abbreviated Month",
  TO_CHAR(hire_date, 'YYYY') AS "Four Digit Year",
  TO_CHAR(hire_date, 'DY') AS "Abbreviated Weekday"
FROM
  employees;

-- 2nd Approach:

SELECT
  employee_id ||' | '||
  first_name ||' | '||
  TO_CHAR(hire_date, 'DD-MON-YYYY') ||' | '||
  TO_CHAR(hire_date, 'MON') ||' | '|| TO_CHAR(hire_date, 'YYYY') ||' | '|| TO_CHAR(hire_date, 'DY') AS "Employee Report"
FROM
  employees;

-- Q10 — ⭐ Final challenge
-- For every employee, display: employee_id, first_name, original hire_date, formatted hire date as: DAY, DD-MON-YYYY
-- Then sort the result by the actual hire_date, from oldest to newest.

SELECT
  employee_id,
  first_name,
  hire_date,
  TRIM(TO_CHAR(hire_date, 'DAY')) ||', '|| TO_CHAR(hire_date, 'DD') ||'-'||
  TRIM(TO_CHAR(hire_date, 'MON')) ||'-'|| TO_CHAR(hire_date, 'YYYY') AS "Formatted Hire Date"
FROM
  employees
ORDER BY
  hire_date;

-- TO_DATE()

-- Q1 — Basic conversion
-- Convert: '15-06-2003'
-- into an Oracle DATE.
-- Use: TO_DATE(..., 'DD-MM-YYYY')
-- Use DUAL.

SELECT
  TO_DATE('15-06-2003', 'DD-MM-YYYY') AS "Converted Date"
FROM
  DUAL;

-- Q2 — Different format
-- Convert: '25/12/2005'
-- into an Oracle DATE.
-- Use: DD/MM/YYYY

SELECT
  TO_DATE('25/12/2005', 'DD/MM/YYYY') AS "Converted Date"
FROM
  DUAL;

-- Q3 — Month name
-- Convert: '17-JUN-2003'
-- into a DATE.
-- Use: DD-MON-YYYY

SELECT
  TO_DATE('17-JUN-2003', 'DD-MON-YYYY') AS "Converted Date"
FROM
  DUAL;

-- Q4 — Full month name
-- Convert: '17-JUNE-2003'
-- into a DATE.
-- Use an appropriate format model.

SELECT
  TO_DATE('17-JUNE-2003', 'DD-MONTH-YYYY') AS "Converted Date"
FROM
  DUAL;

-- Q5 — ⭐ Compare with hire_date
-- Find employees hired on:
-- 17-JUN-2003
-- Return: employee_id, first_name, hire_date
-- Use TO_DATE() rather than relying on implicit conversion.

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  hire_date = TO_DATE('17-JUN-2003', 'DD-MON-YYYY');

-- Q6 — 🔥 Date range
-- Find employees hired between:
-- 01-JAN-2005 and 31-DEC-2005
-- Use TO_DATE() for both boundaries.
-- Return: employee_id, first_name, hire_date

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  hire_date BETWEEN TO_DATE('01-JAN-2005', 'DD-MON-YYYY') AND TO_DATE('31-DEC-2005', 'DD-MON-YYYY');

-- Q7 — ⭐ Date arithmetic
-- Display:, today's date, a date exactly 6 months after 25-JUN-2005
-- Use: TO_DATE() + ADD_MONTHS() Use DUAL.

SELECT
  SYSDATE,
  ADD_MONTHS(TO_DATE('25-JUN-2005', 'DD-MON-YYYY'), 6) AS "Future Date"
FROM
  DUAL;

-- Q8 — 🔥 Compare two dates
-- Using DUAL, display whether: 15-JUN-2005 is earlier than: 20-JUN-2005
-- You'll need to convert both strings into dates before comparing them.

SELECT
  CASE
    WHEN
      TO_DATE('15-JUN-2005', 'DD-MON-YYYY') < TO_DATE('20-JUN-2005', 'DD-MON-YYYY')
    THEN
      'Earlier Date'
    ELSE 
      'Later Date'
  END AS "Date Comparison"
FROM
  DUAL;

-- Q9 — Interview-style scenario
-- Suppose an application provides a hire date as text: '21/05/2005'
-- You need to find employees whose hire_date is after this date.
-- Return: employee_id, first_name, hire_date
-- Convert the supplied text using TO_DATE().

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  hire_date > TO_DATE('21/05/2005', 'DD/MM/YYYY');

-- Q10 — ⭐ Final challenge
-- Suppose a report provides these two dates as strings:
-- Start Date: '01-JAN-2004'
-- End Date:   '31-DEC-2005'
-- Find all employees whose hire_date falls within that period.
-- Return: employee_id, first_name, hire_date
-- Use TO_DATE() explicitly for both boundaries.

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  hire_date BETWEEN TO_DATE('01-JAN-2004', 'DD-MON-YYYY') AND TO_DATE('31-DEC-2005', 'DD-MON-YYYY');

-- Date Arithmetic & Date Comparison
-- HR Schema Practice

-- Q1. Display employee_id, first_name, hire_date, and the date 30 days after hiring.

SELECT
  employee_id,
  first_name,
  hire_date,
  hire_date + 30 AS "30 Days after hiring"
FROM
  employees;

-- Q2. Display employees who were hired more than 30 days ago.

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  hire_date < SYSDATE - 30;

-- Q3 Display employees whose hire date was within the last 90 days relative to today.

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  hire_date >= SYSDATE - 90;

-- Q4 Display employee_id, first_name, hire_date, and the date 1 year after hiring.

SELECT
  employee_id,
  first_name,
  hire_date,
  ADD_MONTHS(hire_date, 12)
FROM
  employees;

-- Q5. ⭐ Find employees whose 5-year anniversary has already passed.

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  ADD_MONTHS(hire_date, 60) < SYSDATE;

-- Q6. Find employees whose 10-year anniversary will occur within the next 12 months.

SELECT
  employee_id,
  first_name,
  hire_date
FROM
  employees
WHERE
  ADD_MONTHS(hire_date, 120) BETWEEN SYSDATE AND ADD_MONTHS(SYSDATE, 12);

-- Q7. 🔥 Display every employee's: employee_id, first_name, hire_date, months of service, years of service
-- Use MONTHS_BETWEEN().

SELECT
  employee_id,
  first_name,
  hire_date,
  TRUNC(MONTHS_BETWEEN(SYSDATE, hire_date), 2) AS "Months of Service",
  ROUND(MONTHS_BETWEEN(SYSDATE, hire_date) / 12, 2) AS "Years of Service"
FROM
  employees;

-- Q8. ⭐ Final
-- Find employees whose service is between 5 and 10 years inclusive.
-- Return: employee_id, first_name, hire_date, years of service

SELECT
  employee_id,
  first_name,
  hire_date,
  ROUND(MONTHS_BETWEEN(SYSDATE, hire_date) / 12, 2) AS "Years of Service"
FROM
  employees
WHERE
  MONTHS_BETWEEN(SYSDATE, hire_date) BETWEEN 5 AND 10;
