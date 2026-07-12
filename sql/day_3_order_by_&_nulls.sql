SELECT
  first_name,
  commission_pct
FROM
  employees
ORDER BY
  commission_pct;

SELECT
  first_name,
  commission_pct
FROM
  employees
ORDER BY
  commission_pct DESC;

SELECT
  first_name,
  commission_pct
FROM
  employees
ORDER BY
  commission_pct ASC NULLS FIRST;

SELECT
  first_name,
  commission_pct
FROM
  employees
ORDER BY
  commission_pct DESC NULLS LAST;

SELECT
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
ORDER BY
  salary;

SELECT
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
ORDER BY
  salary DESC;

SELECT
  *
FROM
  employees
ORDER BY
  first_name;

SELECT
  *
FROM
  employees
ORDER BY
  hire_date;

SELECT
  *
FROM
  employees
ORDER BY
  hire_date DESC;

SELECT
  *
FROM
  employees
ORDER BY
  first_name DESC;

SELECT
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
ORDER BY
  department_id,
  salary DESC;

SELECT
  *
FROM
  employees
ORDER BY
  job_id,
  salary DESC;

SELECT
  *
FROM
  employees
ORDER BY
  manager_id,
  first_name;