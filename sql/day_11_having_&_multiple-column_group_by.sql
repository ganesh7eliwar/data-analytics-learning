-- HAVING
-- SYNTAX

/*
SELECT
  group_column,
  aggregate_function(column)
FROM
  table_name
WHERE
  row_condition
GROUP BY
  group_column
HAVING
  aggregate_function
ORDER BY
  group_column;
*/

-- Example 1

SELECT
  department_id AS "Department ID",
  COUNT(*) AS "Total Empoyees"
FROM
  employees
GROUP BY
  department_id
HAVING
  COUNT(*) > 5
ORDER BY
  department_id;

/*
Business Meaning
Group Employees by department.
Count Employees in each department.
Keep only groups where the COUNT is greater than 5.
*/

-- Example 2

SELECT
  department_id AS "Department ID",
  ROUND(AVG(salary), 2) AS "Average Salary"
FROM
  employees
GROUP BY
  department_id
HAVING
  AVG(salary) > 8000
ORDER BY
  department_id;

/*
Business Question
Whcich departments pay an average salary above 8000?
*/

-- Example 3

SELECT
  department_id AS "Department ID",
  MAX(salary) AS "Highest Salary"
FROM
  employees
GROUP BY
  department_id
HAVING
  MAX(salary) > 10000
ORDER BY
  department_id;

/*
Business Question
Departments whose Highest salary exceeds 10000
*/

-- Example 4

/*
Using WHERE and HAVING together
very common in interviews
*/

SELECT
  department_id AS "Department ID",
  COUNT(*) AS "Total Employees"
FROM
  employees
WHERE
  salary > 5000
GROUP BY
  department_id
HAVING
  COUNT(*) > 3
ORDER BY
  department_id;

/*
Read this like a Business Analyst:
1. Ignore employees earning 5000 or less.
2. Group the remaining employees by department.
3. Count employees in each department.
4. Show only departments with more than 3 remaining employees.
Notice how WHERE and HAVING solve different problems.
*/

-- Practical SQL Challeng (HR Schema)

-- Show departments having more than 5 employees?

SELECT
  department_id AS "Department ID",
  COUNT(*) AS "Employee Count"
FROM
  employees
GROUP BY
  department_id
HAVING
  COUNT(*) > 5
ORDER BY
  department_id;

-- Show departments whose average salary is greater than 7000.

SELECT
  department_id AS "Department ID",
  AVG(salary) AS "Average Salary"
FROM
  employees
GROUP BY
  department_id
HAVING
  AVG(salary) > 7000
ORDER BY
  department_id;

-- Show job IDs having more than 3 employees.

SELECT
  job_id AS "Job ID",
  COUNT(*) AS "Employee Count"
FROM
  employees
GROUP BY
  job_id
HAVING
  COUNT(*) > 3
ORDER BY
  job_id;

-- Show departments whose maximum salary exceeds 15000.

SELECT
  department_id AS "Department ID",
  MAX(salary) AS "Highest Salary"
FROM
  employees
GROUP BY
  department_id
HAVING
  MAX(salary) > 15000
ORDER BY
  department_id;

-- Multi-Column GROUP BY
-- SYNTAX

/*
SELECT
  column_1,
  column_2,
  aggregate_function(column_3)
FROM
  employees
GROUP BY
  column_1,
  column_2;
*/

-- Example 1

SELECT
  department_id AS "Department ID",
  job_id AS "Job ID",
  COUNT(*) AS "Employee Count"
FROM
  employees
GROUP BY
  department_id,
  job_id
ORDER BY
  department_id,
  job_id;

/*
Business Question.
Count employees by Department and Job role
*/

-- Example 2

SELECT
  department_id AS "Department ID",
  job_id AS "Job ID",
  AVG(salary) "Average Salary"
FROM
  employees
GROUP BY
  department_id,
  job_id
ORDER BY
  department_id,
  job_id;

/*
Business Question.
Average Salary by Department and Job role.
*/

-- Example 3

SELECT
  department_id AS "Department ID",
  job_id AS "Job ID",
  MAX(salary) AS "Highest Salary"
FROM
  employees
GROUP BY
  department_id,
  job_id
ORDER BY
  department_id,
  job_id;

/* Business Question
Maximum Salary by Department and Job
*/

-- Multi-Column GROUP BY with HAVING:

SELECT
  department_id AS "Department ID",
  job_id AS "Job ID",
  COUNT(*) AS "Employee Count"
FROM
  employees
GROUP BY
  department_id,
  job_id
HAVING
  COUNT(*) > 2
ORDER BY
  department_id,
  job_id;

/*
Business Question:
Show Only department_id, combinations having more than two Employees.
*/

-- Practical SQL Challeng (HR Schema)
-- Find the number of employees for each department and job.

SELECT
  department_id AS "Department ID",
  job_id AS "Job ID",
  COUNT(*) AS "Employee Count"
FROM
  employees
GROUP BY
  department_id,
  job_id
ORDER BY
  department_id,
  job_id;

-- Find the average salary for each department and job.

SELECT
  department_id AS "Department ID",
  job_id AS "Job ID",
  AVG(salary) AS "Average Salary"
FROM
  employees
GROUP BY
  department_id,
  job_id
ORDER BY
  department_id,
  job_id;

-- Find the maximum salary for each department and job.

SELECT
  department_id AS "Department ID",
  job_id AS "Job ID",
  MAX(salary) AS "Highest Salary"
FROM
  employees
GROUP BY
  department_id,
  job_id
ORDER BY
  department_id,
  job_id;

-- Show only department-job combinations having more than 2 employees.

SELECT
  department_id AS "Department ID",
  job_id AS "Job ID",
  COUNT(*) AS "Employee Count"
FROM
  employees
GROUP BY
  department_id,
  job_id
HAVING
  COUNT(*) > 2
ORDER BY
  department_id,
  job_id;

-- Practice 1
-- Find the total salary for each department and job.

SELECT
  department_id AS "Department ID",
  job_id AS "Job ID",
  SUM(salary) AS "Total Salary"
FROM
  employees
GROUP BY
  department_id,
  job_id
ORDER BY
  department_id,
  job_id;

-- Practice 2
-- Find the minimum salary for each department and job.

SELECT
  department_id AS "Department ID",
  job_id AS "Job ID",
  MIN(salary) as "Lowest Salary"
FROM
  employees
GROUP BY
  department_id,
  job_id
ORDER BY
  department_id,
  job_id;

-- Practice 3
-- Find the maximum salary for each department and job.

SELECT
  department_id AS "Department ID",
  job_id AS "Job ID",
  MAX(salary) AS "Highest Salary"
FROM
  employees
GROUP BY
  department_id,
  job_id
ORDER BY
  department_id,
  job_id;

-- Practice 4
-- Find the average salary for each manager_id and department.

SELECT
  manager_id AS "Manager ID",
  department_id AS "Department ID",
  AVG(salary) AS "Average Salary"
FROM
  employees
GROUP BY
  manager_id,
  department_id
ORDER BY
  manager_id,
  department_id;

-- Practice 5
-- Find the number of employees for each manager_id and job_id.

SELECT
  manager_id AS "Manager ID",
  job_id AS "Job ID",
  COUNT(*) AS "Total Employees"
FROM
  employees
GROUP BY
  manager_id,
  job_id
ORDER BY
  manager_id,
  job_id;

-- Practice 6
-- Display only those department-job combinations that have more than 2 employees.

SELECT
  department_id AS "Department ID",
  job_id AS "Job ID",
  COUNT(*) AS "Employee Count"
FROM
  employees
GROUP BY
  department_id,
  job_id
HAVING
  COUNT(*) > 2
ORDER BY
  department_id,
  job_id;

-- Practice 7
-- Display the average salary for each department and job, but include only combinations where the average salary is greater than 6000.

SELECT
  department_id AS "Department ID",
  job_id AS "Job ID",
  AVG(salary) AS "Average Salary"
FROM
  employees
GROUP BY
  department_id,
  job_id
HAVING
  AVG(salary) > 6000
ORDER BY
  department_id,
  job_id;

-- Practice 8
-- Display the earliest hire date for each department and job.

SELECT
  department_id AS "Department ID",
  job_id AS "Job ID",
  MIN(hire_date) AS "Earliest Hire Date"
FROM
  employees
GROUP BY
  department_id,
  job_id
ORDER BY
  department_id,
  job_id;

-- Practice 9
-- Display the latest hire date for each department and job.

SELECT
  department_id AS "Department ID",
  job_id AS "Job ID",
  MAX(hire_date) AS "Latest Hire Date"
FROM
  employees
GROUP BY
  department_id,
  job_id
ORDER BY
  department_id,
  job_id;
