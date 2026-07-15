SELECT
  SUM(salary) AS "Total Payroll"
FROM
  employees;

SELECT
  SUM(salary) AS "Total salary of Dept 90"
FROM
  employees
WHERE
  department_id = 90;

SELECT
  SUM(commission_pct) AS "Total Commission to Employees"
FROM
  employees;

SELECT
  SUM(salary)
FROM
  employees
WHERE
  salary > 10000;

-- Practice 1

SELECT
  SUM(salary) AS "Salary Paid to all Employees"
FROM
  employees;

-- Practice 2

SELECT
  SUM(salary) AS "Salary Paid to Dept 60"
FROM
  employees
WHERE
  department_id = 60;

-- Practice 3

SELECT
  SUM(salary) AS "Salary"
FROM
  employees
WHERE
  salary > 12000;

-- Practice 4

SELECT
  SUM(salary) "Salary"
FROM
  employees
WHERE
  hire_date > TO_DATE('01-01-2005', 'DD-MM-YYYY');

-- SELECT
--   first_name, salary
-- FROM
--   employees
-- WHERE
--   hire_date > TO_DATE('01-01-2005', 'DD-MM-YYYY')
-- ORDER BY
--   salary desc;

-- Practice 5

SELECT
  SUM(commission_pct) AS "Total Commission"
FROM
  employees;

SELECT
  SUM(commission_pct) AS "Total Commission"
FROM
  employees
WHERE
  commission_pct is NOT NULL;

-- Practice 6

SELECT
  SUM(salary) AS "Salary <> 90"
FROM
  employees
WHERE
  department_id <> 90;

-- Practice 7

SELECT
  SUM(salary)
FROM
  employees
WHERE
  job_id LIKE '%REP';

-- Practice 8

SELECT
  SUM(salary)
FROM
  employees
WHERE
  first_name LIKE 'S%';

SELECT
  first_name, salary
FROM
  employees
WHERE
  first_name LIKE 'S%';

-- Practice 9

SELECT
  SUM(salary) AS "Total Salary", SUM(commission_pct) AS "Total Commission"
FROM
  employees;

-- Practice 10

SELECT
  SUM(salary) AS "Total Salary"
FROM
  employees
WHERE
  department_id NOT IN (60, 90);