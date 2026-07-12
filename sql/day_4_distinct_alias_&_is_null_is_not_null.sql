SELECT
  DISTINCT(job_id)
FROM
  employees;

SELECT
  DISTINCT(department_id)
FROM
  employees
ORDER BY
  department_id;

SELECT
  DISTINCT(manager_id)
FROM
  employees
ORDER BY
  manager_id;
  
SELECT
  DISTINCT(job_id), department_id
FROM
  employees
ORDER BY
  job_id DESC;

SELECT
  DISTINCT(department_id), job_id
FROM
  employees
ORDER BY
  department_id;

SELECT
  DISTINCT
  department_id, job_id
FROM
  employees
ORDER BY
  department_id, job_id;

SELECT
  first_name AS "Employee Name",
  last_name AS "Surname",
  hire_date AS "Joining Date"
FROM
  employees
ORDER BY
  hire_date DESC;

SELECT
  first_name AS "Employee Name",
  manager_id AS "Manager ID"
FROM
  employees
WHERE
  manager_id IS NULL;

SELECT
  first_name,
  manager_id
FROM
  employees
WHERE
  manager_id IS NOT NULL
ORDER BY
  employee_id;

SELECT
  first_name AS "Employee Name",
  commission_pct AS "Commission (%)"
FROM
  employees
WHERE
  commission_pct IS NOT NULL;

SELECT
  first_name AS "Employee Name",
  commission_pct AS "Commission (%)"
FROM
  employees
WHERE
  commission_pct IS NULL;

SELECT
    first_name,
    email
FROM
    employees
WHERE
    email = '';

SELECT
    first_name,
    email
FROM
    employees
WHERE
    email IS NULL;

SELECT
    employee_id,
    first_name,
    manager_id
FROM
    employees
WHERE
    manager_id IS NULL;

SELECT
    first_name,
    salary,
    commission_pct
FROM
    employees
WHERE
    commission_pct IS NOT NULL
ORDER BY
    commission_pct DESC;

SELECT
    first_name,
    commission_pct
FROM
    employees
WHERE
    commission_pct IS NULL;

SELECT
    first_name AS "Employee Name",
    salary AS "Monthly Salary",
    department_id AS "Department"
FROM
    employees
WHERE
    department_id = 90
ORDER BY
    salary DESC;

SELECT
    first_name,
    department_id,
    manager_id
FROM
    employees
WHERE
    department_id = 60
    AND manager_id IS NOT NULL
ORDER BY
    first_name;

SELECT
  first_name AS "Employee Name",
  salary AS "Monthly Salary",
  department_id AS "Department ID"
FROM
  employees
WHERE
  (
    department_id = 60
    OR
    department_id = 90
  )
AND
  manager_id IS NOT NULL
ORDER BY
  salary DESC;