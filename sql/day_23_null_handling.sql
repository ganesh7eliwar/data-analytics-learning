-- NULL Handling in SQL
-- NULL & NVL()

-- Q1 Find employees whose commission_pct is NULL.
-- Return: employee_id, first_name, commission_pct

SELECT
  employee_id,
  first_name,
  commission_pct
FROM
  employees
WHERE
  commission_pct IS NULL;

-- Q2 Find employees whose commission_pct is not NULL.

SELECT
  employee_id,
  first_name,
  commission_pct
FROM
  employees
WHERE
  commission_pct IS NOT NULL;

-- Q3. Display every employee's employee_id, first_name, and commission_pct.
-- Replace NULL commission percentages with 0 using NVL().

SELECT
  employee_id,
  first_name,
  NVL(commission_pct, 0) AS "Commission PCT"
FROM
  employees;

-- Q4 Display: employee_id, first_name, salary, commission_pct, salary + commission amount
-- Assume commission amount is: salary * commission_pct
-- Use NVL() so employees without a commission don't produce NULL.

SELECT
  employee_id,
  first_name,
  salary,
  NVL(commission_pct, 0) AS "Commission PCT",
  salary * NVL(commission_pct, 0) AS "Commission Amount"
FROM
  employees;

-- Q5. ⭐ Find employees whose commission percentage is greater than 10%.
-- Make sure NULL commission percentages aren't incorrectly included.

SELECT
  employee_id,
  first_name,
  salary,
  commission_pct
FROM
  employees
WHERE
  commission_pct > .10;

-- Q6. Display every employee and create a column: Has Commission
-- Return: 'Yes' if commission_pct is present, 'No' if commission_pct is NULL
-- Use CASE.

SELECT
  employee_id,
  first_name,
  CASE
    WHEN
      NVL(commission_pct, 0) > 0
    THEN
      'Yes'
    ELSE
      'No'
    END AS "Has Commission"
FROM
  employees;

-- 2nd Approach

SELECT
  employee_id,
  first_name,
  CASE
    WHEN
      commission_pct IS NOT NULL
    THEN
      'Yes'
    ELSE
      'No'
    END AS "Has Commission"
FROM
  employees;

-- Q7. 🔥 Display: employee_id, first_name, salary, commission_pct, total_compensation
-- Calculate: salary + (salary × commission_pct)
-- Treat NULL commission as 0.

SELECT
  employee_id,
  first_name,
  salary,
  NVL(commission_pct, 0),
  salary + (salary * NVL(commission_pct, 0)) AS "Total Compensation"
FROM
  employees;

-- Q8 ⭐ Final challenge
-- Find employees whose total compensation is greater than 10,000, where: total compensation = salary + (salary × commission_pct)
-- Treat NULL commission as 0.

SELECT
  employee_id,
  first_name,
  salary,
  salary + (salary * NVL(commission_pct, 0)) AS "Total Compensation"
FROM
  employees
WHERE
  salary + (salary * NVL(commission_pct, 0)) > 10000 AND commission_pct IS NOT NULL;

-- 2nd approach: Including Employees who don't receive any commission but has salary > 10000.

SELECT
  employee_id,
  first_name,
  salary,
  salary + (salary * NVL(commission_pct, 0)) AS "Total Compensation"
FROM
  employees
WHERE
  salary + (salary * NVL(commission_pct, 0)) > 10000;

-- NVL2() & COALESCE()

-- Q1 Display: employee_id, first_name, commission_pct, 'Has Commission' if commission exists, 'No Commission' if NULL
-- Use NVL2().

SELECT
  employee_id,
  first_name,
  NVL2(commission_pct, 'Has Commission', 'No Commission') AS "Commission Status"
FROM
  employees;

-- Q2 Display: employee_id, first_name, salary, commission_pct
-- Create a column called Commission Status: 'Eligible' if commission exists, 'Not Eligible' if NULL
-- Use NVL2().

SELECT
  employee_id,
  first_name,
  NVL(commission_pct, 0) AS "Commission PCT", 
  NVL2(commission_pct, 'Eligible', 'Not Eligible') AS "Commission Status"
FROM
  employees;

-- Q3 Using NVL2(), calculate: salary + commission amount
-- If commission_pct is NULL, commission amount should be 0.

SELECT
  NVL2(commission_pct, salary + (salary * commission_pct), 0) AS "Commission Eligible Employees"
FROM
  employees;

-- Q4 ⭐ Display every employee's: employee_id, first_name, commission_pct, commission_pct with NULL replaced by 0
-- Use COALESCE().

SELECT
  employee_id,
  first_name,
  commission_pct,
  COALESCE(commission_pct, 0) AS "Commission PCT with Coalesce"
FROM
  employees;

-- Q5. Use COALESCE() to display: employee_id, first_name, commission_pct, a value called Commission or Salary
-- Return commission_pct when available; otherwise return salary.

SELECT
  employee_id,
  first_name,
  commission_pct,
  COALESCE(commission_pct, salary) AS "Commission or Salary"
FROM
  employees;

-- Q6 🔥 Display: employee_id, first_name, salary, commission_pct, total_compensation
-- Use COALESCE() to treat NULL commission as 0.

SELECT
  employee_id,
  first_name,
  salary,
  NVL(commission_pct, 0) AS "Commission_PCT",
  salary + (salary * COALESCE(commission_pct, 0)) AS Total_Compensation
FROM
  employees;

-- Q7. ⭐ Create a CASE-equivalent using NVL2():
-- commission_pct NOT NULL → 'Commission Available'
-- commission_pct NULL     → 'No Commission'

SELECT
  employee_id,
  first_name,
  salary,
  NVL2(commission_pct, 'Commission Available', 'No Commission') AS "Commission Status"
FROM
  employees;

-- Q8 — Final challenge
-- Find employees whose total compensation exceeds 10,000.
-- Use: salary + (salary × commission_pct)
-- Treat NULL commission as 0 using COALESCE().

SELECT
  employee_id,
  first_name,
  salary,
  salary + (salary * COALESCE(commission_pct, 0)) AS Total_Compensation
FROM
  employees
WHERE
  salary + (salary * COALESCE(commission_pct, 0)) > 10000;
-- Q1 Display: employee_id, first_name, commission_pct, 'Has Commission' if commission exists, 'No Commission' if NULL
-- Use NVL2().

SELECT
  employee_id,
  first_name,
  NVL2(commission_pct, 'Has Commission', 'No Commission') AS "Commission Status"
FROM
  employees;

-- Q2 Display: employee_id, first_name, salary, commission_pct
-- Create a column called Commission Status: 'Eligible' if commission exists, 'Not Eligible' if NULL
-- Use NVL2().

SELECT
  employee_id,
  first_name,
  NVL(commission_pct, 0) AS "Commission PCT", 
  NVL2(commission_pct, 'Eligible', 'Not Eligible') AS "Commission Status"
FROM
  employees;

-- Q3 Using NVL2(), calculate: salary + commission amount
-- If commission_pct is NULL, commission amount should be 0.

SELECT
  NVL2(commission_pct, salary + (salary * commission_pct), 0) AS "Commission Eligible Employees"
FROM
  employees;

-- Q4 ⭐ Display every employee's: employee_id, first_name, commission_pct, commission_pct with NULL replaced by 0
-- Use COALESCE().

SELECT
  employee_id,
  first_name,
  commission_pct,
  COALESCE(commission_pct, 0) AS "Commission PCT with Coalesce"
FROM
  employees;

-- Q5. Use COALESCE() to display: employee_id, first_name, commission_pct, a value called Commission or Salary
-- Return commission_pct when available; otherwise return salary.

SELECT
  employee_id,
  first_name,
  commission_pct,
  COALESCE(commission_pct, salary) AS "Commission or Salary"
FROM
  employees;

-- Q6 🔥 Display: employee_id, first_name, salary, commission_pct, total_compensation
-- Use COALESCE() to treat NULL commission as 0.

SELECT
  employee_id,
  first_name,
  salary,
  NVL(commission_pct, 0) AS "Commission_PCT",
  salary + (salary * COALESCE(commission_pct, 0)) AS Total_Compensation
FROM
  employees;

-- Q7. ⭐ Create a CASE-equivalent using NVL2():
-- commission_pct NOT NULL → 'Commission Available'
-- commission_pct NULL     → 'No Commission'

SELECT
  employee_id,
  first_name,
  salary,
  NVL2(commission_pct, 'Commission Available', 'No Commission') AS "Commission Status"
FROM
  employees;

-- Q8 — Final challenge
-- Find employees whose total compensation exceeds 10,000.
-- Use: salary + (salary × commission_pct)
-- Treat NULL commission as 0 using COALESCE().

SELECT
  employee_id,
  first_name,
  salary,
  salary + (salary * COALESCE(commission_pct, 0)) AS Total_Compensation
FROM
  employees
WHERE
  salary + (salary * COALESCE(commission_pct, 0)) > 10000;
