-- ROW_NUMBER()
-- RANK()
-- DENSE_RANK()

-- ROW_NUMBER()

-- Q1. Assign a row number to every employee based on salary from highest to lowest.
-- Return: employee_id, first_name, salary, salary_row_number

SELECT
  employee_id,
  first_name,
  salary,
  ROW_NUMBER() OVER (
    ORDER BY salary DESC
  ) AS salary_row_number
FROM
  employees;

-- Q2. Assign a row number to every employee based on salary from lowest to highest.

SELECT
  employee_id,
  first_name,
  salary,
  ROW_NUMBER() OVER (
    ORDER BY salary ASC
  ) AS salary_row_number
FROM
  employees;

-- Q3. Assign a row number to employees within each department, ranking them by salary from highest to lowest.
-- Return: employee_id, first_name, department_id, salary, department_salary_row_number

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  ROW_NUMBER() OVER (
    PARTITION BY department_id
    ORDER BY salary DESC
  ) AS department_salary_row_number
FROM
  employees;

-- Q4. Assign a row number to employees within each department based on salary from lowest to highest.

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  ROW_NUMBER() OVER (
    PARTITION BY department_id
    ORDER BY salary ASC
  ) AS department_salary_row_number
FROM
  employees;

-- Q5.  🔥Find the highest-paid employee in each department.
-- Use: ROW_NUMBER() and PARTITION BY.
-- Return: employee_id, first_name, department_id, salary

SELECT
    employee_id,
    first_name,
    department_id,
    salary
FROM (
    SELECT
        employee_id,
        first_name,
        department_id,
        salary,
        ROW_NUMBER() OVER (
            PARTITION BY department_id
            ORDER BY salary DESC
        ) AS department_salary_row_number
    FROM employees
)
WHERE department_salary_row_number = 1;

-- Q6. 🔥Find the second-highest-paid employee in each department using ROW_NUMBER().
-- Return the same four columns.

SELECT
    employee_id,
    first_name,
    department_id,
    salary
FROM (
    SELECT
        employee_id,
        first_name,
        department_id,
        salary,
        ROW_NUMBER() OVER (
            PARTITION BY department_id
            ORDER BY salary DESC
        ) AS department_salary_row_number
    FROM employees
)
WHERE department_salary_row_number = 2;

-- Q7 — Final Challenge
-- Assign a row number to every employee within each department, ranking by:
-- 1. Salary — highest first
-- 2. employee_id — lowest first when salaries are tied
-- Use: ORDER BY salary DESC, employee_id ASC

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  ROW_NUMBER() OVER (
    PARTITION BY
      department_Id
    ORDER BY
      salary DESC, employee_id ASC
  ) AS department_salary_row_number
FROM
  employees;

-- RANK()

-- Q1 Assign a rank to every employee based on salary from highest to lowest.
-- Return: employee_id, first_name, salary, salary_rank

SELECT
  employee_id,
  first_name,
  salary,
  RANK() OVER (
    ORDER BY salary DESC 
  ) AS salary_rank
FROM
  employees;

-- Q2. Assign a rank to employees based on salary from lowest to highest.

SELECT
  employee_id,
  first_name,
  salary,
  RANK() OVER (
    ORDER BY salary
  ) AS salary_rank
FROM
  employees;

-- Q3 Assign a salary rank to employees within each department, with the highest salary receiving rank 1.
-- Return: employee_id, first_name, department_id, salary, department_salary_rank

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  RANK() OVER (
    PARTITION BY department_id
    ORDER BY salary DESC
  ) AS department_salary_rank
FROM
  employees;

-- Q4 Find all highest-paid employees in each department.
-- Use RANK().
-- Remember: if two employees have the same highest salary, both must be returned.

SELECT
  employee_id,
  first_name,
  department_id,
  salary
FROM
  (
    SELECT
      employee_id,
      first_name,
      department_id,
      salary,
      RANK() OVER (
        PARTITION BY department_id
        ORDER BY salary DESC
      ) AS department_salary_rank
    FROM
      employees
  )
WHERE department_salary_rank = 1;

-- Q5 🔥 Find all employees who have the second-highest salary in their department.
-- Use RANK().

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  department_salary_rank
FROM
  (
    SELECT
      employee_id,
      first_name,
      department_id,
      salary,
      RANK() OVER (
        PARTITION BY department_id
        ORDER BY salary DESC
      ) AS department_salary_rank
    FROM
      employees
  )
WHERE department_salary_rank = 2;

-- Q6 🔥 Find employees whose salary ranks in the top 3 within their department.
-- Use RANK().

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  department_salary_rank
FROM
  (
    SELECT
      employee_id,
      first_name,
      department_id,
      salary,
      RANK() OVER (
        PARTITION BY department_id
        ORDER BY salary DESC
      ) AS department_salary_rank
    FROM
      employees
  )
WHERE department_salary_rank <= 3;

-- Q7 — Final Challenge
-- Display every employee with: employee_id, first_name, department_id, salary, their salary rank within the department
-- Order the ranking by: salary DESC, employee_id ASC

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  RANK() OVER (
    PARTITION BY
      department_Id
    ORDER BY
      salary DESC, employee_id ASC
  ) AS department_salary_row_number
FROM
  employees;

-- Chat GPT's Answer:

SELECT
    employee_id,
    first_name,
    department_id,
    salary,
    RANK() OVER (
        PARTITION BY department_id
        ORDER BY salary DESC
    ) AS department_salary_rank
FROM employees
ORDER BY
    department_id,
    salary DESC,
    employee_id ASC;

-- DENSE_RANK()

-- Q1 Assign a dense rank to every employee based on salary from highest to lowest.
-- Return:employee_id, first_name, salary, salary_dense_rank

SELECT
  employee_id,
  first_name,
  salary,
  DENSE_RANK() OVER (
    ORDER BY salary DESC
  ) AS salary_dense_rank
FROM
  employees;

-- Q2. Assign a dense rank to employees within each department, with the highest salary receiving rank 1.
-- Return: employee_id, first_name, department_id, salary, department_salary_dense_rank

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  DENSE_RANK() OVER (
    PARTITION BY department_id
    ORDER BY salary DESC
  ) AS department_salary_dense_rank
FROM
  employees;

-- Q3. Find employees who earn the second-highest distinct salary in the company.
-- Use DENSE_RANK().

SELECT
  employee_id,
  first_name,
  department_id,
  salary
FROM
  (
    SELECT
      employee_id,
      first_name,
      department_id,
      salary,
      DENSE_RANK() OVER (
        ORDER BY salary DESC
      ) AS department_salary_dense_rank
    FROM
      employees
  )
WHERE department_salary_dense_rank = 2;

-- Q4. Find employees who earn the third-highest distinct salary in the company.

SELECT
  employee_id,
  first_name,
  department_id,
  salary
FROM
  (
    SELECT
      employee_id,
      first_name,
      department_id,
      salary,
      DENSE_RANK() OVER (
        ORDER BY salary DESC
      ) AS department_salary_dense_rank
    FROM
      employees
  )
WHERE department_salary_dense_rank = 3;

-- Q5 🔥 Find employees who have the second-highest distinct salary in their department.
-- Use: DENSE_RANK(), PARTITION BY department_id

SELECT
  employee_id,
  first_name,
  department_id,
  salary
FROM
  (
    SELECT
      employee_id,
      first_name,
      department_id,
      salary,
      DENSE_RANK() OVER (
        PARTITION BY department_id
        ORDER BY salary DESC
      ) AS department_salary_dense_rank
    FROM
      employees
  )
WHERE department_salary_dense_rank = 2;

-- Q6 🔥 Find employees whose salary falls within the top 3 distinct salary levels of their department.

SELECT
  employee_id,
  first_name,
  department_id,
  salary
FROM
  (
    SELECT
      employee_id,
      first_name,
      department_id,
      salary,
      DENSE_RANK() OVER (
        PARTITION BY department_id
        ORDER BY salary DESC
      ) AS department_salary_dense_rank
    FROM
      employees
  )
WHERE department_salary_dense_rank <= 3;

-- Q7 — Final Challenge
-- Display every employee with: employee_id, first_name, department_id, salary, salary_rank, dense_salary_rank, row_number

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  RANK() OVER (
        ORDER BY salary DESC
      ) AS salary_rank,
  DENSE_RANK() OVER (
        ORDER BY salary DESC
      ) AS dense_salary_rank,
  ROW_NUMBER() OVER (
    ORDER BY salary DESC
  ) AS row_number
FROM
  employees;

-- Calculating Running Totals

SELECT
  employee_id,
  first_name,
  salary,
  SUM(salary) OVER(
    ORDER BY salary DESC
  ) AS running_total
FROM
  employees;
