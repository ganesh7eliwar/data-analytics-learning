SELECT
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
WHERE
  department_id = 90
AND
  salary > 15000;

SELECT
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
WHERE
  department_id = 60
AND
  salary > 8000;

SELECT
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
WHERE
  department_id = 50
AND
  salary > 5000;

SELECT
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
WHERE
  department_id = 60
OR
  department_id = 90;

SELECT
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
WHERE
  salary < 5000
OR
  salary > 15000;

sELECT
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
WHERE
  department_id = 50
OR
  department_id = 100;

SELECT
  employee_id,
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
WHERE
  NOT department_id = 90;

SELECT
  employee_id,
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
WHERE
  NOT salary > 10000;

SELECT
  employee_id,
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
WHERE
  NOT department_id = 50;

SELECT
  employee_id,
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
WHERE
  (
    department_id = 60
    OR 
    department_id = 90
  )
AND
  salary > 10000;

SELECT
  employee_id,
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
WHERE
  department_id = 60
OR
  department_id = 90
AND
  salary > 10000;

SELECT
  employee_id,
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
WHERE
  department_id = 90
AND
  salary > 15000;

SELECT
  employee_id,
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
WHERE
  department_id = 60
OR
  department_id = 90;

SELECT
  employee_id,
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
WHERE
  NOT department_id = 50;

SELECT
  employee_id,
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
WHERE
  (
    department_id = 60
    OR 
    department_id = 90
  )
AND
  salary > 10000;