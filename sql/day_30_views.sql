-- VIEWS

-- Creating a View:

CREATE VIEW employee_details AS
SELECT
  employee_id,
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees;

SELECT
  *
FROM
  employee_details;

-- View based on a Join:

CREATE VIEW employee_department_details AS
SELECT
  e.employee_id,
  e.first_name,
  e.salary,
  d.department_name
FROM
  employees e
JOIN
  departments d
ON
  e.department_id = d.department_id;

SELECT
  *
FROM
  employee_department_details;

-- Modifying a View:

CREATE OR REPLACE VIEW employee_details AS
SELECT
  employee_id,
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees
WHERE
  salary > 5000;

-- Dropping a View

DROP VIEW employee_details;

-- Q1 — Basic View
-- Create a view named employee_basic_view that contains: employee_id, first_name, last_name, salary
-- from the employees table.
-- Then write a query to display all records from the view.

CREATE VIEW employee_basic_view AS
SELECT
  employee_id,
  first_name,
  last_name,
  salary
FROM
  employees;

SELECT
  *
FROM
  EMPLOYEE_BASIC_VIEW;

-- Q2 — View with WHERE
-- Create a view named high_salary_employees containing employees whose salary is greater than 10,000.
-- Return: employee_id, first_name, salary
-- Then query the view to display the results.

CREATE VIEW high_salary_employees AS
SELECT
  employee_id,
  first_name,
  salary
FROM
  employees
WHERE
  salary > 10000;

SELECT
  *
FROM
  HIGH_SALARY_EMPLOYEES;

-- Q3 — View with a Join
-- Create a view named employee_department_view containing: employee_id, first_name, salary, department_name
-- Use employees and departments.
-- Then query the view.

CREATE VIEW employee_department_view AS
SELECT
  e.employee_id,
  e.first_name,
  e.salary,
  d.department_name
FROM
  employees e
JOIN
  departments d
ON
  e.department_id = d.department_id;

SELECT
  *
FROM
  EMPLOYEE_DEPARTMENT_VIEW;

-- Q4 — CREATE OR REPLACE VIEW
-- Using employee_basic_view from Q1, replace its definition so that it contains: employee_id, first_name, last_name, salary, department_id
-- Then query the updated view.

CREATE OR REPLACE VIEW employee_basic_view AS
SELECT
  employee_id,
  first_name,
  last_name,
  salary,
  department_id
FROM
  employees;

SELECT
  *
FROM
  EMPLOYEE_BASIC_VIEW;

-- Q5 — View + Filtering 🔥
-- Using employee_department_view from Q3, display only employees who belong to the IT department.
-- Don't recreate the view. Query the existing view.

SELECT
  *
FROM
  EMPLOYEE_DEPARTMENT_VIEW
WHERE
  department_name = 'IT';

-- Q6 — Drop a View
-- Write the SQL statement to remove: high_salary_employees
-- from the database.

DROP VIEW high_salary_employees;

-- Q7 — Interview Challenge
-- Suppose you have this view:

CREATE VIEW employee_salary_view AS
SELECT
    employee_id,
    first_name,
    salary
FROM
    employees;

-- Write a query against the view to find employees whose salary is greater than the average salary of all employees.

SELECT
  *
FROM
  employee_salary_view
WHERE
  salary > (
    SELECT
      AVG(salary)
    FROM
      EMPLOYEE_SALARY_VIEW
  );
