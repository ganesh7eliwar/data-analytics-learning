-- Aggregate Window Functions

-- Q1. Display every employee along with the average salary of the company.
-- Return: employee_id, first_name, salary, company_avg_salary
-- Use: AVG() OVER ()

SELECT
  employee_id,
  first_name,
  salary,
  AVG(salary) OVER () AS Company_Average_Salary
FROM
  employees;

-- Q2. Display every employee along with the average salary of their department.
-- Return: employee_id, first_name, department_id, salary, department_avg_salary
-- Use PARTITION BY.

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  AVG(salary) OVER (
    PARTITION BY department_id
  ) AS Department_Average_Salary
FROM
  employees;

-- Q3. Display every employee along with the maximum salary in their department.
-- Return: employee_id, first_name, department_id, salary, department_max_salary

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  MAX(salary) OVER (
    PARTITION BY department_id
  ) AS Department_Maximum_Salary
FROM
  employees;

-- Q4 Display every employee along with the minimum salary in their department.

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  MIN(salary) OVER (
    PARTITION BY department_id
  ) AS Department_Minimum_Salary
FROM
  employees;

-- Q5 Display every employee along with the number of employees in their department.
-- Return: employee_id, first_name, department_id, employee_count
-- Use: COUNT(*) OVER (...)

SELECT
  employee_id,
  first_name,
  department_id,
  COUNT(*) OVER (
    PARTITION BY department_id
  ) AS Employee_Count
FROM
  employees;

-- Q6 🔥 Display every employee's salary and the total salary paid in their department.
-- Return: employee_id, first_name, department_id, salary, department_total_salary

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  SUM(salary) OVER (
    PARTITION BY department_id
  ) AS Department_total_salary
FROM
  employees;

-- Q7 🔥 Display every employee along with:
-- - their salary
-- - department average salary
-- - difference between their salary and department average
-- Return: employee_id, first_name, department_id, salary, department_avg_salary, salary_difference
-- Hint: You can use the window-function expression in a calculation.

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  AVG(salary) OVER (
    PARTITION BY department_id
  ) AS Department_Average_Salary,
  salary - AVG(salary) OVER (
    PARTITION BY department_id
  ) AS Salary_Difference
FROM
  employees;

-- Q8 — Final Challenge
-- Display every employee along with:
-- - employee salary
-- - company average salary
-- - department average salary
-- - department maximum salary
-- Return: employee_id, first_name, department_id, salary, company_avg_salary, department_avg_salary, department_max_salary

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  ROUND(AVG(salary) OVER(), 2) AS Company_Average_Salary,
  ROUND(AVG(salary) OVER(
    PARTITION BY department_id
  ), 2) AS Department_Average_Salary,
  MAX(salary) OVER(
    PARTITION BY department_id
  ) AS Department_Max_Salary
FROM
  employees;
