-- CTEs — Common Table Expressions

-- Find employees whose salary is greater than the company average.
-- Using a subquery:

SELECT
  employee_id,
  first_name,
  salary
FROM
  employees
WHERE salary > (
  SELECT
    AVG(salary)
  FROM
    employees
);

-- The same logic using a CTE:

WITH avg_salary AS (
  SELECT
    AVG(salary) AS average_salary
  FROM
    employees
)
SELECT
  e.employee_id,
  e.first_name,
  e.salary
FROM
  employees e
CROSS JOIN
  avg_salary a
WHERE
  e.salary > a.average_salary;

-- Complicated Analytical Problem:
-- Find employees whose salary is above their department's average salary.

-- Returning Department Wise Average Salary and Employee Count:

SELECT
  d.department_id,
  d.department_name,
  AVG(e.salary) AS department_avg_salary,
  COUNT(*) AS employee_count
FROM
  employees e
LEFT JOIN
  departments d
ON
  d.department_id = e.department_id
GROUP BY
  d.department_id,
  d.department_name
ORDER BY
  d.department_id,
  d.department_name;

-- Using a correlated subquery:

SELECT
  e.employee_id,
  e.first_name,
  e.department_id,
  e.salary
FROM
  employees e
WHERE
  e.salary > (
    SELECT
      AVG(e2.salary)
    FROM
      employees e2
    WHERE
      e2.department_id = e.department_id
);

-- With a CTE, we can separate the calculation:

WITH dept_avg AS (
    SELECT
      department_id,
      AVG(salary) AS avg_salary
    FROM
      employees
    GROUP BY
      department_id
)
SELECT
  e.employee_id,
  e.first_name,
  e.department_id,
  e.salary
  -- d.avg_salary
FROM
  employees e
JOIN
  dept_avg d
ON
  e.department_id = d.department_id
WHERE
  e.salary > d.avg_salary
ORDER BY
  department_id;

-- CTE vs Subquery
-- Subquery

SELECT employee_id,
       first_name,
       salary
FROM employees
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
);

-- CTE

WITH avg_salary AS (
    SELECT AVG(salary) AS avg_salary
    FROM employees
)
SELECT e.employee_id,
       e.first_name,
       e.salary
FROM employees e
CROSS JOIN avg_salary a
WHERE e.salary > a.avg_salary;

-- Multiple CTEs
-- Syntax:

-- WITH cte1 AS (
--     SELECT ...
-- ),
-- cte2 AS (
--     SELECT ...
-- ),
-- cte3 AS (
--     SELECT ...
-- )
-- SELECT ...
-- FROM cte1
-- JOIN cte2
--     ON ...
-- JOIN cte3
--     ON ...;

-- Employees earning above their department average, along with their department name.

WITH dept_avg AS (
    SELECT department_id,
           AVG(salary) AS avg_salary
    FROM employees
    GROUP BY department_id
),
employee_details AS (
    SELECT employee_id,
           first_name,
           department_id,
           salary
    FROM employees
)
SELECT e.employee_id,
       e.first_name,
       e.department_id,
       e.salary,
       d.avg_salary
FROM employee_details e
JOIN dept_avg d
    ON e.department_id = d.department_id
WHERE e.salary > d.avg_salary;

-- CTE with Aggregation
-- Find departments whose average salary is greater than 8,000.

WITH dept_salary AS (
    SELECT department_id,
           AVG(salary) AS avg_salary
    FROM employees
    GROUP BY department_id
)
SELECT department_id,
       avg_salary
FROM dept_salary
WHERE avg_salary > 8000;

-- CTE with Window Functions
-- Find the highest-paid employee in each department.

WITH ranked_employees AS (
    SELECT employee_id,
           first_name,
           department_id,
           salary,
           ROW_NUMBER() OVER (
               PARTITION BY department_id
               ORDER BY salary DESC
           ) AS rn
    FROM employees
)
SELECT employee_id,
       first_name,
       department_id,
       salary
FROM ranked_employees
WHERE rn = 1;

-- CTE with ROW_NUMBER() — Another Example
-- Find the top 3 highest-paid employees in each department.

WITH ranked_employees AS (
    SELECT employee_id,
           first_name,
           department_id,
           salary,
           ROW_NUMBER() OVER (
               PARTITION BY department_id
               ORDER BY salary DESC
           ) AS rn
    FROM employees
)
SELECT employee_id,
       first_name,
       department_id,
       salary
FROM ranked_employees
WHERE rn <= 3;

-- Q1 — Basic CTE
-- Using the Oracle employees table:
-- Create a CTE named high_salary_employees that contains employees whose salary is greater than 10000.
-- Then use the CTE in the main query to return: employee_id, first_name, salary
-- Your result should contain only employees whose salary is greater than 10,000.

WITH high_salary_employees AS (
  SELECT
    employee_id,
    first_name,
    salary
  FROM
    employees
  WHERE
    salary > 10000
)
SELECT
  *
FROM
  high_salary_employees;

-- Q2 — CTE + Aggregation
-- Now let's add another important pattern.
-- Using the employees table:
-- Create a CTE named dept_salary that calculates the average salary for each department.

-- The CTE should return: department_id, avg_salary
-- Then, in the outer query, return only departments whose average salary is greater than 8000.

-- Expected structure:
-- WITH ...
-- AS (
--     SELECT ...
--     FROM employees
--     GROUP BY ...
-- )
-- SELECT ...
-- FROM ...
-- WHERE ...
-- Write the complete query.

WITH dept_salary AS (
  SELECT
    department_id,
    AVG(salary) AS department_avg_salary
  FROM
    employees
  GROUP BY
    department_id
)
SELECT
  department_id
FROM
  dept_salary
WHERE
  department_avg_salary > 8000;

-- Q3 — Multiple CTEs
-- Now let's introduce the next level: using more than one CTE in the same query.
-- Using the employees table:
-- Find employees whose salary is greater than their department's average salary, and return: employee_id, first_name, department_id, salary, avg_salary

-- Requirements
-- Create a CTE called dept_avg that calculates: department_id, avg_salary

-- Then use that CTE in the outer query by joining it to employees.
-- Important: Use a normal JOIN based on department_id. Don't use a correlated subquery—we're specifically practicing the CTE approach here.
-- Write the complete query.

WITH dept_avg AS (
  SELECT
    department_id,
    AVG(salary) AS department_avg_salary
  FROM
    employees
  GROUP BY
    department_id
),
employee_details AS (
  SELECT
    employee_id,
    first_name,
    department_id,
    salary
  FROM
    employees
)
SELECT
  e.employee_id,
  e.first_name,
  e.department_id,
  e.salary,
  d.department_avg_salary
FROM
  employee_details e
JOIN
  dept_avg d
ON
  e.department_id = d.department_id
WHERE
  e.salary > d.department_avg_salary;

-- The employee_details CTE isn't actually necessary here.
-- You could simplify your query to:

WITH dept_avg AS (
    SELECT
        department_id,
        AVG(salary) AS avg_salary
    FROM employees
    GROUP BY department_id
)
SELECT
    e.employee_id,
    e.first_name,
    e.department_id,
    e.salary,
    d.avg_salary
FROM employees e
JOIN dept_avg d
    ON e.department_id = d.department_id
WHERE e.salary > d.avg_salary;

-- This produces the same logical result.

-- Q4 — CTE + Window Function
-- Using the employees table:
-- Find the highest-paid employee in each department.

-- Return: employee_id, first_name, department_id, salary

-- Requirements
-- Create a CTE named ranked_employees.
-- Inside the CTE:
-- - Use ROW_NUMBER()
-- - Partition by department_id
-- - Order by salary DESC
-- - Give the result the alias rn
-- Then, in the outer query, return only:
-- rn = 1
-- This is a pattern you've already learned with ROW_NUMBER(). Now we're combining it with CTEs.
-- Write the complete query.

WITH ranked_employees AS (
  SELECT
    employee_id,
    first_name,
    department_id,
    salary,
    ROW_NUMBER() OVER (
      PARTITION BY department_id
      ORDER BY salary DESC
    ) AS rn
  FROM
    employees
)
SELECT
  *
FROM
  ranked_employees
WHERE
  rn = 1;

-- Q5 — Multiple CTEs in a Pipeline
-- Now let's make the CTE problem more realistic.

-- Using the employees table: Find the top 3 highest-paid employees in each department, but only consider employees whose salary is greater than 5,000.
-- Return: employee_id, first_name, department_id, salary, rn

-- Requirements
-- Use two CTEs:
-- CTE 1 — filtered_employees
-- - Select employees whose salary > 5000.

-- CTE 2 — ranked_employees
-- - Use ROW_NUMBER()
-- - Partition by department_id
-- - Order by salary DESC
-- - Assign the alias rn
-- - This CTE should use filtered_employees as its source.

-- Finally:
-- rn <= 3
-- in the outer query.

-- This tests whether you understand the CTE → CTE → final query pipeline, rather than just writing multiple independent CTEs.
-- Write the complete query.

WITH filtered_employees AS (
  SELECT
    employee_id,
    first_name,
    department_id,
    salary
  FROM
    employees
  WHERE
    salary > 5000
), ranked_employees AS (
  SELECT
    employee_id,
    first_name,
    department_id,
    salary,
    ROW_NUMBER() OVER (
      PARTITION BY department_id
      ORDER BY salary DESC
    ) AS rn
  FROM
    filtered_employees
)
SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  rn
FROM
  ranked_employees
WHERE
  rn <= 3;

-- Q6 — CTE + JOIN + Aggregation

-- Let's now practice a very common Data Analyst pattern.
-- Find the number of employees in each department, then return only departments having more than 5 employees.

-- Requirements:
-- Create a CTE called dept_employee_count containing:
-- - department_id
-- - employee_count

-- Then use the CTE in the outer query to return:
-- - department_id
-- - employee_count
-- where:
-- employee_count > 5

-- Use GROUP BY inside the CTE and filter in the outer query.
-- Write the complete query.

WITH dept_employee_count AS (
  SELECT
    department_id,
    COUNT(*) AS employee_count
  FROM
    employees
  GROUP BY
    department_id
)
SELECT
  department_id,
  employee_count
FROM
  dept_employee_count
WHERE
  employee_count > 5;

-- Q7 — CTE + JOIN + Business Analysis

-- Now let's combine CTEs with something you already know very well: JOINs.
-- Using employees and departments:
-- Find departments whose average employee salary is greater than 8,000, and display:
-- - department_id
-- - department_name
-- - avg_salary

-- Requirements
-- Create a CTE named dept_avg that calculates:
-- department_id
-- avg_salary
-- from employees.

-- Then join that CTE with departments to obtain the department name.
-- Finally, return only departments where:
-- avg_salary > 8000
-- Expected logical structure
-- employees
--     ↓
-- CTE: calculate department average
--     ↓
-- JOIN departments
--     ↓
-- filter avg_salary > 8000

-- Don't use a subquery. Use the CTE + JOIN approach.
-- Write the complete query.

WITH dept_avg AS (
  SELECT
    e.department_id,
    d.department_name,
    AVG(e.salary) AS department_avg_salary
  FROM
    employees e
  LEFT JOIN
    departments d
  ON
    e.department_id = d.department_id
  GROUP BY
    e.department_id,
    d.department_name
)
SELECT
  department_id,
  department_name,
  department_avg_salary
FROM
  dept_avg
WHERE
  department_avg_salary > 8000;

-- Alternative Approach:

WITH dept_avg AS (
    SELECT
        department_id,
        AVG(salary) AS avg_salary
    FROM employees
    GROUP BY department_id
)
SELECT
    d.department_id,
    d.department_name,
    da.avg_salary
FROM departments d
JOIN dept_avg da
    ON d.department_id = da.department_id
WHERE da.avg_salary > 8000;

-- Q8 — The Most Important CTE Pattern Yet 🔥

-- Now we're going to combine CTE + window function + filtering, which is one of the most common analytical SQL patterns.
-- Using employees: Find the second-highest-paid employee in each department.

-- Return: employee_id, first_name, department_id, salary

-- Requirements
-- Create a CTE called ranked_employees.
-- Inside it:

-- ROW_NUMBER() OVER (
--     PARTITION BY department_id
--     ORDER BY salary DESC
-- )

-- as: rn
-- Then use the outer query to return only: rn = 2

-- Important
-- Don't use RANK() or DENSE_RANK() yet.

-- We're specifically practicing: CTE → ROW_NUMBER → outer filtering
-- Write the complete query.

WITH ranked_employees AS (
  SELECT
    employee_id,
    first_name,
    department_id,
    salary,
    ROW_NUMBER() OVER (
      PARTITION BY department_id
      ORDER BY salary DESC
    ) AS rn
  FROM
    employees
)
SELECT
  employee_id,
  first_name,
  department_id,
  salary
FROM
  ranked_employees
WHERE
  rn = 2;

-- Q9 — CTE Referencing Another CTE

-- Now let's test an important concept from earlier: a later CTE can use an earlier CTE.
-- Using employees: Find departments whose employee count is greater than the average number of employees per department.

-- This requires two logical stages.
-- CTE 1 — dept_count
-- Calculate: department_id, employee_count
-- using GROUP BY department_id.

-- CTE 2 — avg_dept_count
-- Calculate the average of those department employee counts.
-- It should use dept_count as its source.

-- Final query
-- Return: department_id, employee_count

-- for departments where:
-- employee_count > average_department_count
-- Logical flow
-- employees
--     ↓
-- dept_count
--     ↓
-- avg_dept_count
--     ↓
-- final query
-- This is an important pattern because we're no longer simply filtering raw employee data—we're aggregating an already aggregated result.
-- Write the complete query.

WITH dept_count AS (
  SELECT
    department_id,
    COUNT(*) AS employee_count
  FROM
    employees
  GROUP BY
    department_id
), avg_dept_count AS (
  SELECT
    AVG(employee_Count) average_department_count
  FROM
    dept_count
)
SELECT
  dc.department_id,
  dc.employee_count
FROM
  dept_count dc
CROSS JOIN
  avg_dept_count adc
WHERE
  dc.employee_count > adc.average_department_count;

-- Q10 — CTE vs Subquery

-- Let's test whether you understand when a CTE actually improves the structure of a query.
-- Using employees: Find employees whose salary is greater than the average salary of their department.

-- Write the query using a CTE, not a correlated subquery.
-- Return: employee_id, first_name, department_id, salary, avg_salary

-- Requirements
-- Create a CTE called: dept_avg

-- It should calculate: department_id, avg_salary

-- Then join it to employees and return employees whose salary is greater than their department's average.

-- This is similar to something you've already solved, but now I want you to write it without any unnecessary CTEs or joins.
-- Write the complete query.

WITH dept_avg AS (
  SELECT
    department_id,
    ROUND(AVG(salary), 2) AS avg_salary
  FROM
    employees
  GROUP BY
    department_id
)
SELECT
  e.employee_id,
  e.first_name,
  da.department_id,
  e.salary,
  da.avg_salary
FROM
  employees e
JOIN
  dept_avg da
ON
  e.department_id = da.department_id
WHERE
  e.salary > da.avg_salary;

-- Q11 — CTE + Conditional Aggregation

-- Now let's introduce another high-value analytical pattern.
-- Using employees:

-- For each department, calculate:
-- - department_id
-- - total number of employees
-- - number of employees earning more than 10000

-- Use one CTE named dept_salary_stats.
-- Inside the CTE, use:
-- - GROUP BY
-- - COUNT(*)
-- - CASE
-- Then return the results from the CTE.
-- Expected columns
-- department_id
-- total_employees
-- high_salary_employees
-- Hint
-- The conditional count can be constructed using the pattern:
-- SUM(
--     CASE
--         WHEN ... THEN 1
--         ELSE 0
--     END
-- )

-- You've already learned both CASE and aggregation separately. Now we're combining them with a CTE.
-- Write the complete query.

WITH dept_salary_stats AS (
  SELECT
    department_id,
    COUNT(*) AS total_employees,
    SUM(
      CASE
        WHEN salary > 10000 THEN 1
        ELSE 0
      END
    ) AS high_salary_employees
  FROM
    employees
  GROUP BY
    department_id
)
SELECT
  department_id,
  total_employees,
  high_salary_employees
FROM
  dept_salary_stats;

-- Q12 — CTE + Multiple Aggregated Metrics

-- Let's take the same concept one step further.
-- Using employees, create a CTE named dept_stats that calculates for each department:
-- - department_id
-- - total_employees
-- - avg_salary
-- - highest_salary
-- - lowest_salary
-- - high_salary_employees — employees earning more than 10000

-- Then, in the outer query, return only departments where:
-- avg_salary > 8000
-- Requirements
-- Inside the CTE, use:
-- - COUNT(*)
-- - AVG()
-- - MAX()
-- - MIN()
-- - SUM(CASE...)
-- - GROUP BY
-- The outer query should simply select the requested columns and apply the filter.

-- This is a realistic department-level reporting query and combines concepts you've already learned rather than introducing a new SQL feature.
-- Write the complete query.

WITH dept_stats AS (
  SELECT
    department_id,
    COUNT(*) AS total_employees,
    ROUND(AVG(salary), 2) AS avg_salary,
    MAX(salary) AS hightest_salary,
    MIN(salary) AS lowest_salary,
    SUM(
      CASE
        WHEN salary > 10000 THEN 1
        ELSE 0
      END
    ) AS high_salary_employees
  FROM
    employees
  GROUP BY
    department_id
)
SELECT
  *
FROM
  dept_stats
WHERE
  avg_salary > 8000;

-- Q13 — CTE + Window Function + Business Logic 🔥

-- Now let's move into a very common interview pattern.
-- Using employees: For every employee, calculate their department's average salary, 
-- then identify whether the employee earns above or below the department average.

-- Return:
-- - employee_id
-- - first_name
-- - department_id
-- - salary
-- - department_avg_salary
-- - salary_status

-- Where salary_status should be: 'Above Average'
-- when the employee's salary is greater than the department average, otherwise: 'Below or Equal'

-- Requirements
-- Create a CTE named employee_salary_analysis.
-- Inside the CTE:
--   - Return the employee details
--   - Calculate the department average using a window function:
-- AVG(salary) OVER (
--     PARTITION BY department_id
-- )
-- - Give it the alias department_avg_salary.

-- Then, in the outer query, use CASE to create salary_status.
-- Logical structure
-- employees
--     ↓
-- CTE
--     ↓
-- department average using window function
--     ↓
-- outer query
--     ↓
-- CASE
--     ↓
-- salary_status
-- Important
-- This time do not use GROUP BY or a JOIN.

-- We're specifically testing whether you understand that a window function can calculate the department average while preserving every employee row.
-- Write the complete query.

WITH employee_salary_analysis AS (
  SELECT
    employee_id,
    first_name,
    department_id,
    salary,
    AVG(salary) OVER (
      PARTITION BY department_id
    ) AS department_avg_salary
  FROM
    employees
)
SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  department_avg_salary,
  CASE
    WHEN salary > department_avg_salary THEN 'Above Average'
    ELSE 'Below Or Equal'
  END AS salary_status
FROM
  employee_salary_analysis;

-- Q14 — CTE + RANK() + Ties 🔥

-- Now we're going to combine CTEs with another window function you've already mastered.
-- Find all employees who have the highest salary in their department.

-- The word "all" is important.
-- If two employees in the same department both earn 10,000, both must appear in the result.
-- Return: employee_id, first_name, department_id, salary

-- Requirements
-- Create a CTE named ranked_employees.
-- Inside the CTE:
-- RANK() OVER (
--     PARTITION BY department_id
--     ORDER BY salary DESC
-- )
-- as:
-- salary_rank

-- Then the outer query should return only:
-- salary_rank = 1
-- Important
-- Use RANK(), not ROW_NUMBER().
-- Why?
-- Because:
-- ROW_NUMBER()
-- 10,000 → 1
-- 10,000 → 2
-- but:
-- RANK()
-- 10,000 → 1
-- 10,000 → 1

-- We want both employees if they're tied for the highest salary.
-- Write the complete query.

WITH ranked_employees AS (
  SELECT
    employee_id,
    first_name,
    department_id,
    salary,
    RANK() OVER (
      PARTITION BY department_id
      ORDER BY salary DESC
    ) AS salary_rank
  FROM
    employees
)
SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  salary_rank
FROM
  ranked_employees
WHERE
  salary_rank = 1;

-- Q15 — CTE + LAG() 🔥

-- Let's now combine CTEs with another window function you've already mastered: LAG().
-- Using employees: For each employee, show their salary and the salary of the previous employee when ordered by employee_id.

-- Return: employee_id, first_name, salary, previous_salary, salary_difference
-- Where: salary_difference = salary - previous_salary

-- Requirements
-- Create a CTE named: employee_salary_history

-- Inside it:
-- - Select employee_id
-- - Select first_name
-- - Select salary
-- - Use LAG(salary) ordered by employee_id
-- - Alias it as previous_salary

-- Then, in the outer query, calculate:
-- salary - previous_salary
-- as: salary_difference

-- Important
-- Do not calculate the salary difference inside the same CTE.

-- We're specifically testing the pattern:
-- CTE
--  ↓
-- LAG()
--  ↓
-- outer query
--  ↓
-- calculation using LAG result
-- Write the complete query.

WITH employee_salary_history AS (
  SELECT
    employee_id,
    first_name,
    salary,
    LAG(salary) OVER (
      ORDER BY employee_id
    ) AS previous_salary
  FROM
    employees
)
SELECT
  employee_id,
  first_name,
  salary,
  previous_salary,
  salary - previous_salary AS salary_difference
FROM
  employee_salary_history;

-- Q16 — CTE + LEAD() + Future Comparison

-- Let's now mirror the previous problem using LEAD().
-- Using employees: For each employee, show their salary and the salary of the next employee when ordered by employee_id.

-- Return: employee_id, first_name, salary, next_salary, salary_difference
-- Where: salary_difference = next_salary - salary

-- Requirements
-- Create a CTE named: employee_salary_future
-- Inside the CTE:
-- - Select employee_id
-- - Select first_name
-- - Select salary
-- - Use LEAD(salary) ordered by employee_id
-- - Alias it as next_salary

-- Then, in the outer query, calculate: next_salary - salary
-- as: salary_difference

-- Again, do not calculate the difference inside the CTE.

WITH employee_salary_future AS (
  SELECT
    employee_id,
    first_name,
    salary,
    LEAD(salary) OVER(
      ORDER BY employee_id
    ) AS next_salary
  FROM
    employees
)
SELECT
  employee_id,
  first_name,
  salary,
  next_salary,
  next_salary - salary AS salary_difference
FROM
  employee_salary_future;

-- Q17 — CTE + Top-N + Department Filter 🔥

-- Let's do one more important analytical pattern before we move toward more advanced CTE concepts.
-- Find the top 2 highest-paid employees in each department, but only for departments that have at least 5 employees.

-- Return: employee_id, first_name, department_id, salary, rn

-- Requirements
-- Use two CTEs.
-- CTE 1 — dept_count
-- Calculate the number of employees in each department:
-- department_id
-- employee_count

-- CTE 2 — ranked_employees
-- Use only departments from dept_count where:
-- employee_count >= 5

-- Then rank employees within those departments using:
-- ROW_NUMBER() OVER (
--     PARTITION BY department_id
--     ORDER BY salary DESC
-- )
-- as rn.

-- Final query
-- Return only:
-- rn <= 2
-- Logical pipeline
-- employees
--      ↓
-- dept_count
--      ↓
-- filter departments >= 5 employees
--      ↓
-- rank employees within those departments
--      ↓
-- rn <= 2

-- This question is intentionally combining several things you've already learned:
-- CTEs + GROUP BY + JOIN + ROW_NUMBER + filtering
-- Write the complete query.

WITH dept_count AS (
  SELECT
    department_id,
    COUNT(*) AS employee_count
  FROM
    employees
  GROUP BY
    department_id
), ranked_employees AS (
  SELECT
    e.employee_id,
    e.first_name,
    e.department_id,
    e.salary,
    -- dc.employee_count,
    ROW_NUMBER() OVER (
      PARTITION BY e.department_Id
      ORDER BY e.salary DESC
    ) AS rn
  FROM
    employees e
  JOIN
    dept_count dc
  ON
    e.department_Id = dc.department_id
  WHERE
    dc.employee_count >= 5
)
SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  rn
  -- employee_count
FROM
  ranked_employees
WHERE
  rn <= 2;

-- Find employees whose salary is greater than the average salary of their own department.
-- First write the solution using a subquery.

SELECT
    e.employee_id,
    e.first_name,
    e.department_id,
    e.salary
FROM
  employees e
WHERE
  e.salary > (
    SELECT
      AVG(e2.salary)
    FROM
      employees e2
    WHERE
      e2.department_id = e.department_id
  );
