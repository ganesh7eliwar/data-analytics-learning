SELECT
  COUNT(*)
FROM
  employees;

SELECT
  COUNT(manager_id) "Managers assigned to employees"
FROM
  employees;

SELECT
  COUNT(DISTINCT department_id) AS "Total Departments"
FROM
  employees;

SELECT
  DISTINCT department_id
FROM
  employees
ORDER BY
  department_id;

SELECT
  COUNT(*) AS "Total Employees"
FROM
  employees;

SELECT
  COUNT(manager_id) AS "Assigned Total Managers"
FROM
  employees;

SELECT
  COUNT(commission_pct) AS "Employees with Commission"
FROM
  employees;

SELECT
  COUNT(DISTINCT department_id) "Total Departments"
FROM
  employees;

SELECT
  COUNT(email) AS "Employees with Email"
FROM
  employees;

SELECT
  COUNT(phone_number) AS "Employees with Phone Number"
FROM
  employees;

SELECT
  COUNT(*) - COUNT(commission_pct) "Employees without Commission"
FROM
  employees;

SELECT
  COUNT(*) 
FROM
  (
  SELECT
    department_id
  FROM
    employees
  GROUP BY
    department_id
  );
