-- AVG() Aggreagate Function

SELECT
  AVG(salary) AS "Average Salary"
FROM
  employees;

SELECT
  AVG(commission_pct) AS "Average Commssion"
FROM
  employees
WHERE
  job_id = 'SA_REP'
  OR
  department_id = 80;

SELECT
  AVG(salary) AS "Average Salary"
FROM
  employees
WHERE
  salary > 10000;

-- MIN() Aggreage Function

SELECT
  MIN(salary) AS "Minium Salary"
FROM
  employees;

SELECT
  MIN(hire_date) AS "Earliest Hire Date"
FROM
  employees;

SELECT
  MIN(job_id) AS "First Job ID"
FROM
  employees;

SELECT
  MIN(salary) AS "Minimum Salary"
FROM
  employees
WHERE
  department_id = 90;

-- MAX() Aggregate Function

SELECT
  MAX(salary) AS "Maximum Salary"
FROM
  employees;

SELECT
  MAX(hire_date) AS "Latest Hire Date"
FROM
  employees;

SELECT
  MAX(salary) AS "Highest Salary"
FROM
  employees
WHERE
  department_id = 90;

SELECT
  MAX(job_id) as "Last Job ID"
FROM
  employees;

-- Schema Practice (Mixed Revision)
-- Practice 1

SELECT
  COUNT(*) AS "Total Employees"
FROM
  employees;

-- Practice 2

SELECT
  SUM(salary) AS "Total Salary"
FROM
  employees
WHERE
  department_id = 60;

-- Practice 3

SELECT
  AVG(salary) AS "Average Salary"
FROM
  employees
WHERE
  hire_date > TO_DATE('01-01-2005', 'DD-MM-YYYY');

SELECT
  first_name,
  salary,
  hire_date
FROM
  employees
WHERE
  hire_date > TO_DATE('01-01-2005', 'DD-MM-YYYY');

SELECT
  SUM(salary) / COUNT(*) AS "Average Salary"
FROM
  employees
WHERE
  hire_date > TO_DATE('01-01-2005', 'DD-MM-YYYY');

-- Practice 4

SELECT
  MIN(salary) AS "Minimum Salary"
FROM
  employees
WHERE
  job_id LIKE '%REP';

SELECT
  first_name,
  salary
FROM
  employees
WHERE
  job_id LIKE '%REP';

-- Practice 5

SELECT
  MAX(salary) as "Max Salary"
FROM
  employees
WHERE
  first_name LIKE 'S%';

SELECT
  first_name,
  salary
FROM
  employees
WHERE
  first_name LIKE 'S%';

-- Practice 6

SELECT
  MIN(hire_date) AS "Earliest Hire Date"
FROM
  employees
WHERE
  department_id <> 90;

SELECT
  department_id,
  hire_date
FROM
  employees
WHERE
  department_id <> 90
ORDER BY
  hire_date;

-- Practice 7

SELECT
  MAX(hire_date) AS "Latest Hire Date"
FROM
  employees
WHERE
  salary > 10000;

SELECT
  first_name,
  salary,
  hire_date
FROM
  employees
WHERE
  salary > 10000
ORDER BY
  hire_date DESC;

-- Practice 8

SELECT
  COUNT(DISTINCT department_id) AS "Total Unique Departments"
FROM
  employees;

-- Practice 9

SELECT
  AVG(commission_pct) AS "Average Commission Of Dept 80"
FROM
  employees
WHERE
  department_id = 80;

-- Practice 10

SELECT
  MAX(salary)
FROM
  employees
WHERE
  hire_date > TO_DATE('01-01-2005', 'DD-MM-YYYY')
  AND
  department_id IN (60, 90, 100);

SELECT
  first_name,
  salary
FROM
  employees
WHERE
  hire_date > TO_DATE('01-01-2005', 'DD-MM-YYYY')
  AND
  department_id IN (60, 90, 100)
ORDER By
  salary DESC;

-- Practice 11

SELECT
  SUM(salary) /  COUNT(salary) AS "Average Salary"
FROM
  employees;

-- Practice 12

SELECT 
  COUNT(*)
FROM 
  employees;

SELECT 
  COUNT(commission_pct)
FROM 
  employees;

SELECT 
  SUM(commission_pct)
FROM 
  employees;

SELECT 
  AVG(commission_pct)
FROM 
  employees;