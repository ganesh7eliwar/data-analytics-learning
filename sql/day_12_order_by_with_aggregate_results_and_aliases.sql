-- Sort directly using an aggregate function.

SELECT
  department_id,
  AVG(salary)
FROM
  employees
GROUP BY
  department_id
ORDER BY
  AVG(salary) DESC;

-- Giving an Alias to the Aggregate Expression.

SELECT
  department_id AS "Department ID",
  AVG(salary) AS "Average Salary"
FROM
  employees
GROUP BY
  department_id
ORDER BY
  "Average Salary" DESC;

-- Sorting by more than one column.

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
  "Average Salary" DESC,
  department_id ASC;

-- ORDER BY Column Position.

SELECT
  department_id AS "Department ID",
  AVG(salary) AS "Average Salary"
FROM
  employees
GROUP BY
  department_id
ORDER BY
  2 DESC;

-- Output Prediction:

SELECT
  department_id,
  COUNT(*) AS employee_count
FROM
  employees
GROUP BY
  department_id
ORDER BY
  employee_count DESC;

-- HR Schema Practice
-- Display each department with its average salary and sort by the average salary (highest first).

SELECT
  department_id,
  AVG(salary) AS average_salary
FROM
  employees
GROUP BY
  department_id
ORDER BY
  average_salary DESC;

-- Display each job with the number of employees and sort by employee count (highest first).

SELECT
  job_id,
  COUNT(*) AS employee_count
FROM
  employees
GROUP BY
  job_id
ORDER BY
  employee_count DESC;

-- Display each department with the total salary paid and sort by total salary (highest first).

SELECT
  department_id,
  SUM(salary) AS total_salary
FROM
  employees
GROUP BY
  department_id
ORDER BY
  total_salary DESC;

-- Display each manager with the average salary of their team and sort by average salary (highest first).

SELECT
  manager_id,
  AVG(salary) AS average_salary
FROM
  employees
GROUP BY
  manager_id
ORDER BY
  average_salary DESC;

-- Display each department and job with the maximum salary, then sort by maximum salary (highest first).

SELECT
  manager_id,
  job_id,
  MAX(salary) AS maximum_salary
FROM
  employees
GROUP BY
  manager_id,
  job_id
ORDER BY
  maximum_salary DESC;