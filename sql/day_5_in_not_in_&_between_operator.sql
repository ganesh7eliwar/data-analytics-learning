SELECT
  first_name AS "Employee Name",
  salary AS "Salary",
  department_id AS "Department ID",
  commission_pct AS "Commission (%)"
FROM
  employees
WHERE
(
  department_id = 90
  OR
  commission_pct IS NOT NULL
)
AND
  salary > 8000
ORDER BY
  salary DESC;

SELECT
  department_id AS "Department ID"
FROM
  employees
WHERE
  department_id NOT IN (60, 90, NULL);

SELECT
  first_name AS "Employee Name",
  department_id AS "Department ID"
FROM
  employees
WHERE
  department_id NOT IN (60, 90, 100)
ORDER BY
  department_id;

SELECT
  first_name,
  salary
FROM
  employees
WHERE
  salary BETWEEN 5000 AND 12000
ORDER BY
  salary DESC;

SELECT
  first_name AS "Employee Name",
  hire_date AS "Joining Date"
FROM
  employees
WHERE
  hire_date
  BETWEEN
  TO_DATE('01-JAN-2005', 'DD-MON-YYYY')
  AND
  TO_DATE('31-DEC-2007', 'DD-MON-YYYY')
ORDER BY
  hire_date;

SELECT
  first_name "Employee Name",
  department_id "Department ID"
FROM
  employees
WHERE
  department_id NOT IN (30, 50, 80);

SELECT
  first_name AS "Employee Name",
  job_id AS "Job ID"
FROM
  employees
WHERE
  job_id NOT IN ('IT_PROG', 'SA_REP');

SELECT
  first_name AS "Employee Name",
  salary AS "Salary",
  department_id AS "Department ID"
FROM
  employees
WHERE
  department_id NOT IN (60, 90)
ORDER BY
  salary DESC;

SELECT
  first_name AS "Employee First Name",
  salary AS "Employee Salary"
FROM
  employees
WHERE
  salary BETWEEN 5000 AND 12000;

SELECT
  first_name AS "First Name",
  salary AS "Salary"
FROM
  employees
WHERE
  salary BETWEEN 5000 AND 12000
ORDER BY
  salary DESC;

SELECT
  first_name AS "Employee Name",
  salary AS "Salary",
  department_id AS "Department ID"
FROM
  employees
WHERE
  salary
BETWEEN
  9000
  AND
  12000
ORDER BY
  first_name,
  salary,
  department_id DESC;

SELECT
  first_name AS "First Name",
  last_name AS "Last Name",
  salary AS "Salary",
  hire_date AS "Joining Date",
  department_id AS "Department ID"
FROM
  employees
WHERE
  hire_date
  BETWEEN
  TO_DATE('01-JAN-2001', 'DD-MON-YYYY')
  AND
  TO_DATE('31-DEC-2003', 'DD-MON-YYYY')
ORDER BY
  hire_date;

SELECT
  first_name AS "First Name",
  last_name AS "Last Name",
  salary AS "Salary",
  hire_date AS "Joining Date",
  department_id AS "Department ID"
FROM
  employees
WHERE
  hire_date
  BETWEEN
  TO_DATE('01-JAN-2004', 'DD-MON-YYYY')
  AND
  TO_DATE('31-DEC-2005', 'DD-MON-YYYY')
ORDER BY
  hire_date;

SELECT
  first_name AS "First Name",
  last_name AS "Last Name",
  salary AS "Salary",
  hire_date AS "Joining Date",
  department_id AS "Department ID"
FROM
  employees
WHERE
  hire_date
  BETWEEN
  TO_DATE('01-JAN-2006', 'DD-MON-YYYY')
  AND
  TO_DATE('31-DEC-2008', 'DD-MON-YYYY')
ORDER BY
  hire_date;

SELECT
  first_name AS "Employee Name",
  salary AS "Salary",
  department_id AS "Department ID"
FROM
  employees
WHERE
  department_id IN (60, 90)
AND
  salary BETWEEN 7000 AND 15000
ORDER BY
  salary DESC;

SELECT
  first_name AS "Employee Name",
  salary AS "Salary",
  job_id AS "Job ID"
FROM
  employees
WHERE
  job_id NOT IN ('SA_REP')
AND
  salary BETWEEN 6000 AND 12000;

SELECT
  DISTINCT department_id
FROM
  employees
WHERE
  department_id NOT IN (90)
ORDER BY
  department_id;

SELECT
  first_name
FROM
  employees
WHERE
  commission_pct = NULL;

SELECT
  first_name,
  department_id
FROM
  employees
WHERE
  department_id IN (NULL);