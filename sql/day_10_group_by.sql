SELECT
  department_id AS "Department ID",
  job_id AS "Job ID",
  manager_id AS "Manager ID",
  COUNT(*) AS "Total Employees",
  AVG(salary) AS "Average Salary",
  SUM(salary) AS "Total Salary",
  MIN(salary) AS "Lowest Salary",
  MAX(salary) AS "Highest Salary"
FROM
  employees
GROUP BY
  department_id, job_id, manager_id
ORDER BY
  department_id;

SELECT
  department_id AS "Department ID",
  COUNT(*) AS "Total Employees"
FROM
  employees
GROUP BY
  department_id;

SELECT
  department_id AS "Department ID",
  SUM(salary) AS "Total Salary"
FROM
  employees
GROUP BY
  department_id;

SELECT
  department_id AS "Department ID",
  AVG(salary) AS "Average Salary"
FROM
  employees
GROUP BY
  department_id;

SELECT
  department_id AS "Department ID",
  MAX(salary) AS "Highest Salary"
FROM
  employees
GROUP BY
  department_id;

-- Practice 1

SELECT
  department_id AS "Department ID",
  MIN(salary) AS "Lowest Salary"
FROM
  employees
GROUP BY
  department_id
ORDER BY
  department_id;

-- Practice 2

SELECT
  department_id AS "Department ID",
  MAX(salary) as "Highest Salary"
FROM
  employees
GROUP BY
  department_id
ORDER BY
  department_id;

-- Practice 3

SELECT
  job_id AS "Job ID",
  AVG(salary) AS "Average Salary"
FROM
  employees
GROUP BY
  job_id
ORDER BY
  job_id;

-- Practice 4

SELECT
  job_id AS "Job ID",
  Count(*) AS "Total Employees"
FROM
  employees
GROUP BY
  job_id
ORDER BY
  job_id;

-- Practice 5

SELECT
  department_id AS "Department ID",
  MIN(hire_date) AS "Earliest Hire Date by DEPT"
FROM
  employees
GROUP BY
  department_id
ORDER BY
  department_id;

-- Practice 6

SELECT
  department_id AS "Department ID",
  MAX(hire_date) AS "Latest Hire Date by DEPT"
FROM
  employees
GROUP BY
  department_id
ORDER BY
  department_id;

-- Practice 7

SELECT
  job_id AS "Job ID",
  SUM(salary) AS "Total Salary"
FROM
  employees
GROUP BY
  job_id
ORDER BY
  job_id;

-- Practice 8

SELECT
  department_id AS "Department ID",
  COUNT(*) AS "Total Employees"
FROM
  employees
GROUP BY
  department_id
ORDER BY
  department_id;

-- Practice 9

SELECT
  department_id AS "Department ID",
  AVG(salary) AS "Average Salary"
FROM
  employees
WHERE
  department_id > 50
GROUP BY
  department_id
ORDER BY
  department_id;

SELECT
  department_id,
  COUNT(first_name)
FROM
  employees
GROUP BY
  department_id
ORDER BY
  department_id;