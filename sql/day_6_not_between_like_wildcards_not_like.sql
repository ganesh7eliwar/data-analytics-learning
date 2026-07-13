SELECT
  first_name AS "First Name",
  last_name AS "Last Name",
  salary AS "Salary",
  hire_date AS "Joining Date",
  department_id AS "Department ID"
FROM
  employees
WHERE
  hire_date NOT BETWEEN
  TO_DATE('01-JAN-2006', 'DD-MON-YYYY')
  AND
  TO_DATE('31-DEC-2008', 'DD-MON-YYYY')
ORDER BY
  hire_date;

SELECT
  first_name AS "First Name", 
  hire_date AS "Joining Date"
FROM
  employees
WHERE
  hire_date  NOT BETWEEN 
  TO_DATE('01-JAN-2005', 'DD-MON-YYYY') 
  AND
  TO_DATE('31-DEC-2007', 'DD-MON-YYYY') 
ORDER BY
  hire_date;

SELECT
  first_name AS "Employee Name",
  salary AS "Salary"
FROM
  employees
WHERE
  salary NOT BETWEEN
  7000
  AND
  12000
ORDER BY
  salary DESC;

SELECT
  first_name AS "Employee Name",
  hire_date AS "Joining Date"
FROM
  employees
WHERE
  hire_date NOT BETWEEN
  TO_DATE('01-JAN-2004', 'DD-MON_YYYY')
  AND
  TO_DATE('31-DEC-2006', 'DD-MON-YYYY')
ORDER BY
  hire_date;

SELECT
  first_name AS "Employee Name",
  department_id AS "Department ID"
FROM
  employees
WHERE
  department_id NOT BETWEEN
  50 AND 90;

SELECT
  first_name AS "Employee Name",
  salary AS "Salary"
FROM
  employees
WHERE
  salary < 8000 OR salary > 15000;

SELECT
  first_name AS "Employee Name",
  salary AS "Salary"
FROM
  employees
WHERE
  salary NOT BETWEEN
  8000 AND 15000;

SELECT
  first_name,
  salary
FROM
  employees
WHERE
  salary NOT BETWEEN 9000 AND 12000
ORDER BY
  salary;

SELECT
  employee_id AS "Employee ID",
  first_name AS "First Name",
  last_name AS "Last Name",
  salary AS "Salary",
  job_id AS "Designation",
  department_id AS "Department ID"
FROM
  employees
WHERE
  salary NOT BETWEEN
  2000 AND 5000
  AND
  (
    department_id IN (50, 60, 70, 80, 90)
    OR
    department_id IS NULL
  )
ORDER BY
  employee_id ASC,
  first_name ASC,
  salary DESC,
  department_id ASC;

SELECT
  first_name AS "First Name",
  last_name AS "Last Name",
  email AS "Email"
FROM
  employees
WHERE
  first_name = 'Steven';

SELECT
  first_name AS "First Name",
  department_id AS "Department ID"
FROM
  employees
WHERE
  first_name LIKE 'Lex';

SELECT
  first_Name AS "Employee Name",
  job_id AS "Designation"
FROM
  employees
WHERE
  job_id LIKE 'IT_PROG';

SELECT
  first_name AS "Employee Name",
  hire_date AS "Joining Date"
FROM
  employees
WHERE
  hire_date LIKE TO_DATE ('07-06-2002', 'DD-MM-YYYY');

-- SELECT
--   hire_date,
--   COUNT(*)
-- FROM
--   employees
-- GROUP BY
--   hire_dat
-- HAVING
--   COUNT(*) > 1;

SELECT
  first_name AS "Employee Name"
FROM
  employees
WHERE
  first_name = 'Steven';

SELECT
  first_name AS "Employee Name"
FROM
  employees
WHERE
  first_name LIKE 'Steven';

SELECT
  first_name AS "Employee Name",
  email AS "Email ID"
FROM
  employees
WHERE
  first_name LIKE 'A%';

SELECT
  first_name AS "Employee Name",
  email AS "Email ID"
FROM
  employees
WHERE
  first_name LIKE 'S%';

SELECT
  first_name AS "Employee Name",
  job_id AS "Job ID"
FROM
  employees
WHERE
  job_id LIKE '%REP';

SELECT
  first_name AS "Employee Name",
  job_id AS "Job ID"
FROM
  employees
WHERE
  job_id LIKE '%MGR%';

SELECT
  first_name AS "Employee Name",
  email AS "Email ID"
FROM
  employees
WHERE
  email LIKE '%K%';

SELECT
  first_name AS "Employee Name"
FROM
  employees
WHERE
  first_name LIKE '%a';

SELECT
  first_name AS "Employee Name"
FROM
  employees
WHERE
  first_name LIKE '%a%';

SELECT
  first_name AS "Employee Name"
FROM
  employees
WHERE
  first_name LIKE '____';

SELECT
  first_name AS "Employee Name"
FROM
  employees
WHERE
  first_name LIKE '_____';

SELECT
  first_name AS "Employee Name"
FROM
  employees
WHERE
  first_name LIKE 'S____';

SELECT
 first_name AS "Employee Name"
FROM
  employees
WHERE
  first_name LIKE '_____n';

SELECT
  first_name AS "Employee Name",
  email AS "Email ID"
FROM
  employees
WHERE
  email LIKE '_____';

SELECT
  first_name AS "Employee Name",
  job_id AS "Job ID"
FROM
  employees
WHERE
  job_id LIKE 'SA______';

SELECT
  first_name AS "Employee Name"
FROM
  employees
WHERE
  first_name = 'Steven';

SELECT
  first_name AS "Employee Name"
FROM
  employees
WHERE
  first_name LIKE 'Steven';

SELECT
  first_name AS "Employee Name"
FROM
  employees
WHERE
  first_name LIKE 'S%';

SELECT
  first_name AS "Employee Name"
FROM
  employees
WHERE
  first_name LIKE '_a_%';

SELECT
  first_name AS "Employee Name",
  department_id AS "Department ID"
FROM
  employees
WHERE
  first_name NOT LIKE 'S%'
AND
  department_id = 90;

SELECT
  first_name AS "Employee Name"
FROM
  employees
WHERE
  first_name LIKE '%a%'
AND
  first_name NOT LIKE 'S%';