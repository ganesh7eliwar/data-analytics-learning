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