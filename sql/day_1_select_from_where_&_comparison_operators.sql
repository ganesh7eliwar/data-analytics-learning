SELECT
  *
FROM
  employees;

SELECT
  employee_id,
  first_name,
  salary
FROM
  employees;

SELECT
  first_name,
  last_name
FROM
  employees;

SELECT
  *
FROM
  employees
WHERE
  salary > 10000;

SELECT
  *
FROM
  employees
WHERE
  salary <= 8000;

SELECT
  *
FROM
  employees
WHERE
  department_id <> 90;

SELECT
  *
FROM
  employees
WHERE
  hire_date > '01-01-2007';

SELECT
  employee_id,
  first_name
FROM
  employees
WHERE
  salary > 8000;

SELECT
  first_name,
  last_name,
  email
FROM
  employees;

SELECT
  *
FROM
  employees
WHERE
  salary > 12000;

SELECT
  *
FROM
  employees
WHERE
  department_id <> 50;