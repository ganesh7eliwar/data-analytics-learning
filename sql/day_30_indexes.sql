-- INDEXES

-- Creating an Index
-- Syntax:

-- CREATE INDEX index_name
-- ON table_name (column_name);

-- Example:

CREATE INDEX idx_emp_salary
ON employees (salary);

-- You can also create a composite index:

CREATE INDEX idx_emp_dept_salary
ON employees (department_id, salary);

-- Dropping an Index

DROP INDEX idx_emp_salary;

-- Q1 — Basic Index
-- Create an index named idx_emp_salary on the salary column of employees.

CREATE INDEX idx_emp_salary
ON employees (salary);

-- Q2 — Query Using an Indexed Column Assume idx_emp_salary from Q1 exists.
-- Write a query to find employees whose salary is greater than 10000.

SELECT
  *
FROM
  employees
WHERE
  salary > 10000;

-- Q3 — Composite Index
-- Create a composite index named idx_emp_dept_salary on: department_id, salary
-- in that order.

CREATE INDEX idx_emp_dept_salary
ON employees (department_id, salary);

-- Q6 — Drop an Index
-- Write the SQL statement to remove: idx_emp_salary

DROP INDEX idx_emp_salary;
