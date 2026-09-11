-- Single-Row Subqueries

-- Q1 Find employees whose salary is greater than the average salary.
-- Return: employee_id, first_name, salary

SELECT
  employee_id,
  first_name,
  salary
FROM
  employees
WHERE
  salary > (
    SELECT
      AVG(salary)
    FROM
      employees
  );

-- Q2 Find employees whose salary is equal to the highest salary in the company.

SELECT
  employee_id,
  first_name,
  salary
FROM
  employees
WHERE
  salary = (
    SELECT
      MAX(salary)
    FROM
      employees
  );

-- Q3 Find employees whose salary is less than the average salary.

SELECT
  employee_id,
  first_name,
  salary
FROM
  employees
WHERE
  salary < (
    SELECT
      AVG(salary)
    FROM
      employees
  );

-- Q4 Find the employee(s) who earn the minimum salary.

SELECT
  employee_id,
  first_name,
  salary
FROM
  employees
WHERE
  salary = (
    SELECT
      MIN(salary)
    FROM
      employees
  );

-- Q5 ⭐ Find employees who were hired after the average hire date.
-- Return: employee_id, first_name, hire_date

-- In Oracle, AVG() expects a numeric expression.

-- Q6 Find employees whose salary is greater than the salary of employee 100.

SELECT
  employee_id,
  first_name,
  salary
FROM
  employees
WHERE
  salary > (
    SELECT
      salary
    FROM
      employees
    WHERE
      employee_id = 100
  );

-- Q7 🔥 Find employees who work in the same department as employee 100.
-- Use a single-row subquery.

SELECT
  employee_id,
  first_name,
  department_id
FROM
  employees
WHERE
  department_id = (
    SELECT
      department_id
    FROM
      employees
    WHERE
      employee_id = 100
  );

-- Q8 Find employees whose salary is greater than the salary of employee 100 but less than the maximum salary.

SELECT
  *
FROM
  employees
WHERE
  salary > (
    SELECT
      salary
    FROM
      employees
    WHERE
      employee_id = 100
  )
AND 
  salary < (
    SELECT
      MAX(salary)
    FROM
      employees
  );

-- Q9 ⭐ Find employees whose hire date is equal to the earliest hire date in the company.

SELECT
  *
FROM
  employees
WHERE
  hire_date = (
    SELECT
      MIN(hire_date)
    FROM
      employees
  );

-- Correlated Subqueries:

-- Q1. Find employees whose salary is greater than the average salary of their department.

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

-- Q2. Find employees whose salary is less than the average salary of their department.
-- Return: employee_id, first_name, department_id, salary

SELECT
    e.employee_id,
    e.first_name,
    e.department_id,
    e.salary
FROM
  employees e
WHERE
  e.salary < (
    SELECT
      AVG(e2.salary)
    FROM
      employees e2
    WHERE
      e2.department_id = e.department_id
  );

-- Q3. Find employees whose salary is equal to the highest salary in their department.
-- Return: employee_id, first_name, department_id, salary

SELECT
  e.employee_id,
  e.first_name,
  e.department_id,
  e.salary
FROM
  employees e
WHERE
  e.salary = (
    SELECT
      MAX(e2.salary)
    FROM
      employees e2
    WHERE
      e2.department_id =  e.department_id
  );

-- Q4. Find employees whose salary is greater than the minimum salary of their department.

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
      MIN(e2.salary)
    FROM
      employees e2
    WHERE
      e2.department_id =  e.department_id
  );

-- Q5 Find employees whose salary is less than the maximum salary of their department.

SELECT
  e.employee_id,
  e.first_name,
  e.department_id,
  e.salary
FROM
  employees e
WHERE
  e.salary < (
    SELECT
      MAX(e2.salary)
    FROM
      employees e2
    WHERE
      e2.department_id =  e.department_id
  );

-- Q6. 🔥 Find employees who were hired before the average hire date of their department.
-- Return: employee_id, first_name, department_id, hire_date

-- In Oracle, AVG() expects a numeric expression.

-- Q7. 🔥 Find employees whose salary is greater than the average salary of employees reporting to the same manager.
-- Use manager_id to establish the correlation.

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
      e2.manager_id =  e.manager_id
  );

-- Q8. — Final Challenge
-- Find employees whose salary is greater than the average salary of their department AND whose salary is less than the maximum salary of their department.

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
  )
AND
  e.salary < (
    SELECT
      MAX(e2.salary)
    FROM
      employees e2
    WHERE
      e2.department_id =  e.department_id
  );

-- Multi-Row Subqueries:

-- Q1. Find employees who work in departments located at location_id = 1700.
-- Use a multi-row subquery with IN.
-- Return: employee_id, first_name, department_id

SELECT
  employee_id,
  first_name,
  department_id
FROM
  employees
WHERE
  department_id IN (
    SELECT
      department_id
    FROM
      departments
    WHERE
      location_id = 1700
  );

-- Q2 Find employees whose department is one of the departments managed by employees with manager_id = 100.
-- Use IN.

SELECT
  employee_id,
  first_name,
  department_id
FROM
  employees
WHERE
  department_id IN (
    SELECT
      department_id
    FROM
      employees
    WHERE
      manager_id = 100
  );

-- Q3 Find employees whose salary is greater than ANY salary earned by employees in department 60.
-- Return: employee_id, first_name, salary, department_id

SELECT
  employee_id,
  first_name,
  salary,
  department_id
FROM
  employees
WHERE
  salary > ANY (
    SELECT
      salary
    FROM
      employees
    WHERE
      department_id = 60
  );

-- Q4 Find employees whose salary is greater than ALL salaries earned by employees in department 60.

SELECT
  employee_id,
  first_name,
  salary,
  department_id
FROM
  employees
WHERE
  salary > ALL (
    SELECT
      salary
    FROM
      employees
    WHERE
      department_id = 60
  );

-- Q5 Find employees whose salary is less than ANY salary earned by employees in department 80.

SELECT
  employee_id,
  first_name,
  salary,
  department_id
FROM
  employees
WHERE
  salary < ANY (
    SELECT
      salary
    FROM
      employees
    WHERE
      department_id = 80
  );

-- Q6 Find employees whose salary is less than ALL salaries earned by employees in department 80.

SELECT
  employee_id,
  first_name,
  salary,
  department_id
FROM
  employees
WHERE
  salary < ALL (
    SELECT
      salary
    FROM
      employees
    WHERE
      department_id = 80
  );

-- Q7 🔥 Find employees whose department is located in a city where at least one department exists in the departments table.
-- Use IN and a subquery.

-- SELECT
--   employee_id,
--   first_name,
--   salary,
--   department_id
-- FROM
--   employees
-- WHERE
--   department_id IN (
--     SELECT
--       department_id
--     FROM
--       departments
--     WHERE
--       location_id IS NOT NULL
--   );

SELECT
    e.employee_id,
    e.first_name,
    e.salary,
    e.department_id
FROM
  employees e
WHERE
  e.department_id IN (
    SELECT
      d.department_id
    FROM
      departments d
    WHERE
      d.location_id IN (
        SELECT
          l.location_id
        FROM
          locations l
    )
);

-- Q8 🔥 Find employees whose salary is greater than ALL salaries of employees working in department 50.

SELECT
  employee_id,
  first_name,
  salary,
  department_id
FROM
  employees
WHERE
  salary > ALL (
    SELECT
      salary
    FROM
      employees
    WHERE
      department_id = 50
  );

-- Q9 — Final Challenge
-- Find employees whose salary is greater than ANY salary of employees in department 60 AND less than ALL salaries of employees in department 90.

SELECT
  employee_id,
  first_name,
  salary,
  department_id
FROM
  employees
WHERE
  salary > ANY (
    SELECT
      salary
    FROM
      employees
    WHERE
      department_id = 60
  )
AND
  salary < ALL (
    SELECT
      salary
    FROM
      employees
    WHERE
      department_id = 90
  );
