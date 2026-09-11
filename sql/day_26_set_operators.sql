-- Set Operators:

-- Q1 — UNION
-- Find all unique department IDs that appear in either: employees, departments
-- Use UNION.

SELECT
  department_id
FROM
  employees

UNION

SELECT
  department_id
FROM
  departments;

-- Q2 — UNION ALL
-- Return all department IDs from employees and departments, including duplicates.
-- Use UNION ALL.

SELECT
  department_id
FROM
  employees

UNION ALL

SELECT
  department_id
FROM
  departments

ORDER BY
  department_id;

-- Q3 — INTERSECT
-- Find department IDs that exist in both employees and departments.
-- Use INTERSECT.

SELECT
  department_id
FROM
  employees

INTERSECT

SELECT
  department_id
FROM
  departments;


-- Q4 — MINUS
-- Find department IDs that exist in departments but have no employees.
-- Use MINUS.

SELECT
  department_id
FROM
  departments

MINUS

SELECT
  department_id
FROM
  employees;

-- Q5 Find department IDs that have employees but do not exist in the departments table.
-- Use MINUS.

SELECT
  department_id
FROM
  employees

MINUS

SELECT
  department_id
FROM
  departments;

-- Q6 Find job IDs that exist in both: employees, jobs
-- Use INTERSECT.

SELECT
  job_id
FROM
  employees

INTERSECT

SELECT
  job_id
FROM
  jobs;

-- Q7 🔥 Find unique department_id values associated with employees whose salary is greater than 8000 or employees whose job is IT_PROG.
-- Use UNION.

SELECT
  department_id
FROM
  employees
WHERE
  salary > 8000

UNION

SELECT
  department_id
FROM
  employees
WHERE
  job_id =  'IT_PROG';

-- Q8 🔥 Find employees who are either: earning more than 12000, or working in department 20
-- Return: employee_id, first_name, salary, department_id
-- Use UNION.

SELECT
  employee_id,
  first_name,
  salary,
  department_id
FROM
  employees
WHERE
  salary > 12000

UNION

SELECT
  employee_id,
  first_name,
  salary,
  department_id
FROM
  employees
WHERE
  department_id = 20;

-- Q9 — Final Challenge
-- Find department IDs that:
-- 1. Exist in the departments table
-- 2. Have no employees
-- 3. Use a set operator, not a join or subquery.

SELECT
  department_id
FROM
  departments

MINUS

SELECT
  department_id
FROM
  employees;
