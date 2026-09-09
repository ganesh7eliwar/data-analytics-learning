-- JOIN Family
-- Part 1 — INNER JOIN Practice

-- Q1 — Employee + Department
-- Display: employee_id, first_name, department_id, department_name
-- Join employees with departments.

SELECT
  e.employee_id,
  e.first_name,
  e.department_id,
  d.department_name
FROM
  employees e
INNER JOIN
  departments d
ON
  e.department_id = d.department_id;

-- Q2 — Employee + Job
-- Display: employee_id, first_name, job_id, job_title
-- Join employees with jobs.

SELECT
  e.employee_id,
  e.first_name,
  e.job_id,
  j.job_title
FROM
  employees e
INNER JOIN
  jobs j
ON
  e.job_id = j.job_id;

-- Q3 — Employee + Department + Job
-- Display: employee_id, first_name, department_name, job_title
-- Use three tables.

SELECT
  e.employee_id,
  e.first_name,
  d.department_name,
  j.job_title
FROM
  employees e
INNER JOIN
  departments d
ON
  e.department_id = d.department_id
INNER JOIN
  jobs j
ON
  e.job_id = j.job_id;

-- Q4 — Department Location
-- Display: department_id, department_name, location_id, city
-- Join departments and locations.

SELECT
  d.department_id,
  d.department_name,
  l.location_id,
  l.city
FROM
  departments d
INNER JOIN
  locations l
ON
  d.location_id = l.location_id;

-- Q5 ⭐ — Employees working in a specific city
-- Find employees who work in London.
-- Return: employee_id, first_name, department_name, city
-- You'll need to join:
-- employees → departments → locations

SELECT
  e.employee_id,
  e.first_name,
  d.department_name,
  l.city
FROM
  employees e
INNER JOIN
  departments d
ON
  e.department_id = d.department_id
INNER JOIN
  locations l
ON
  d.location_id = l.location_id
WHERE
  l.city = 'London';

-- Q6 — Salary + Department
-- Find employees whose salary is greater than 10,000.
-- Return: employee_id, first_name, salary, department_name

SELECT
  e.employee_id,
  e.first_name,
  e.salary,
  d.department_name
FROM
  employees e
INNER JOIN
  departments d
ON
  e.department_id = d.department_id
WHERE
  e.salary > 10000;

-- Q7 🔥 — Department employee count
-- Display each department that has employees and show: department_id, department_name, number of employees
-- Use an INNER JOIN + GROUP BY.

SELECT
  e.department_id,
  d.department_name,
  COUNT(e.employee_id) AS "Number Of Employees"
FROM
  employees e
INNER JOIN
  departments d
ON
  e.department_id = d.department_id
GROUP BY
  e.department_id, d.department_name;

-- Q8 ⭐ — Employees and their managers
-- Using the employees table, display: employee's ID, employee's first name, manager's ID, manager's first name
-- This is a SELF JOIN.

SELECT
  e.employee_id,
  e.first_name AS "Employees First Name",
  e.manager_id,
  m.first_name AS "Managers First Name"
FROM
  employees e
JOIN
  employees m
ON
  e.manager_id = m.employee_id;

-- Q9 🔥 — Employees whose manager works in a different department
-- Display: employee ID, employee name, employee department, manager ID, manager name, manager department
-- This requires joining employees to itself twice through aliases.

SELECT
  e.employee_id,
  e.first_name AS "Employee First Name",
  e.department_id AS "Employee Department ID",
  e.manager_id,
  m.first_name AS "Manage First Name",
  m.department_id AS "Manager Department ID"
FROM
  employees e
JOIN
  employees m
ON
  e.manager_id = m.employee_id
WHERE
  e.department_id <> m.department_id;

-- Q10 ⭐ Final challenge — Employee → Department → Location → Country
-- Display: employee_id, first_name, department_name, city, country_name
-- Use the relationship: employees → departments → locations → countries

SELECT
  e.employee_id,
  e.first_name,
  d.department_name,
  l.city,
  c.country_name
FROM
  employees e
INNER JOIN
  departments d
ON
  e.department_id = d.department_id
INNER JOIN
  locations l
ON
  d.location_id = l.location_id
INNER JOIN
  countries c
ON
  l.country_id = c.country_id;

-- LEFT OUTER JOIN

-- Q1 — All employees with department
-- Display: employee_id, first_name, department_id, department_name
-- Use LEFT JOIN with employees as the left table.

SELECT
  e.employee_id,
  e.first_name,
  e.department_id,
  d.department_name
FROM
  employees e
LEFT JOIN
  departments d
ON
  e.department_id = d.department_id;

-- Q2 — All departments, including departments with no employees ⭐
-- Display: department_id, department_name, employee_id, first_name
-- Use departments as the left table.
-- Important: Do not filter out the NULL employee rows.

SELECT
  d.department_id,
  d.department_name,
  e.employee_id,
  e.first_name
FROM
  departments d
LEFT JOIN
  employees e
ON
  d.department_id = e.department_id;

-- Q3 — Find departments with no employees
-- Using a LEFT JOIN, find departments that currently have no employees.
-- Return: department_id, department_name
-- Hint: After the join, check for NULL on the employee side.

SELECT
  d.department_id,
  d.department_name
FROM
  departments d
LEFT JOIN
  employees e
ON
  e.department_id = d.department_id
WHERE
  e.department_id IS NULL;

-- Q4 — Count employees in every department 🔥
-- Display every department, including departments with zero employees: department_id, department_name, employee count
-- Use: LEFT JOIN, GROUP BY, COUNT()

SELECT
  d.department_id,
  d.department_name,
  COUNT(e.employee_id) AS "Employee Count"
FROM
  departments d
LEFT JOIN
  employees e
ON
  d.department_id = e.department_id
GROUP BY
  d.department_id,
  d.department_name;

-- Q5 — All employees and their managers
-- Display every employee: employee ID, employee name, manager ID, manager name
-- Use a LEFT SELF JOIN.
-- Important: Employees who don't have a manager must still appear.

SELECT
  e.employee_id,
  e.first_name "Employee First Name",
  e.manager_id,
  m.first_name AS "Manager First Name"
FROM
  employees e
LEFT JOIN
  employees m
ON
  e.manager_id = m.employee_id;

-- Q6 — Employees without a manager ⭐
-- Using the same self-join, find employees who do not have a manager.
-- Return: employee_id, first_name, manager_id

SELECT
  employee_id,
  first_name "Employee First Name",
  manager_id
FROM
  employees
WHERE
  manager_id IS NULL;

-- Q7 — All departments with their locations
-- Display every department: department_id, department_name, location_id, city
-- Use departments as the left table.

SELECT
  d.department_id,
  d.department_name,
  l.location_id,
  l.city
FROM
  departments d
LEFT JOIN
  locations l
ON
  d.location_id = l.location_id;

-- Q8 — Departments and employee count by location 🔥
-- Display every department, including departments without employees: department_id, department_name, city, number of employees
-- Use: departments → locations → employees with appropriate LEFT JOINs.

SELECT
  d.department_id,
  d.department_name,
  l.city,
  COUNT(e.employee_id) AS "Number of Employees"
FROM
  departments d
LEFT JOIN
  locations l
ON
  d.location_id = l.location_id
LEFT JOIN
  employees e
ON
  d.department_id = e.department_id
GROUP BY
  d.department_id,
  d.department_name,
  l.city;

-- Q9 — ⭐ Salary condition without losing departments
-- Display every department and the employees earning more than 10,000.
-- Return: department_id, department_name, employee_id, first_name, salary
-- Important: Think carefully about where you put the salary > 10000 condition. We want departments with no qualifying employees to remain in the result.

SELECT
  d.department_id,
  d.department_name,
  e.employee_id,
  e.first_name,
  e.salary
FROM
  departments d
LEFT JOIN
  employees e
ON
  d.department_id = e.department_id AND e.salary > 10000;

-- Q10 — 🔥 Interview challenge
-- Display every department with: department_id, department_name, employee count, average salary
-- Departments with no employees should still appear, with appropriate NULL/zero results.
-- Use LEFT JOIN, GROUP BY, COUNT(), and AVG().

SELECT
  d.department_id,
  d.department_name,
  COUNT(e.employee_id) AS "Employee Count",
  ROUND(NVL(AVG(e.salary), 0), 2) AS "Average Salary"
FROM
  departments d
LEFT JOIN
  employees e
ON
  d.department_id = e.department_id
GROUP BY
  d.department_id,
  d.department_name;

-- RIGHT OUTER JOIN

-- Q1 — All departments with employees
-- Display: employee_id, first_name, department_id, department_name
-- Use employees on the left and departments on the right.

SELECT
  e.employee_id,
  e.first_name,
  d.department_id,
  d.department_name
FROM
  employees e
RIGHT JOIN
  departments d
ON
  e.department_id = d.department_id;

-- Q2 — All departments, including those without employees ⭐
-- Display: employee_id, first_name, department_id, department_name
-- Use RIGHT JOIN.
-- Goal: Make sure every department appears.

SELECT
  e.employee_id,
  e.first_name,
  d.department_id,
  d.department_name
FROM
  employees e
RIGHT JOIN
  departments d
ON
  e.department_id = d.department_id;

-- Q3 — Departments with no employees
-- Using RIGHT JOIN, find departments that don't have any employees.
-- Return: department_id, department_name

SELECT
  d.department_id,
  d.department_name
FROM
  employees e
RIGHT JOIN
  departments d
ON
  e.department_id = d.department_id
WHERE
  e.department_id IS NULL;

-- Q4 — All jobs and employees 🔥
-- Display every job, including jobs that currently have no employees.
-- Return: job_id, job_title, employee_id, first_name
-- Use: employees RIGHT JOIN jobs

SELECT
  j.job_id,
  j.job_title,
  e.employee_id,
  e.first_name
FROM
  employees e
RIGHT JOIN
  jobs j
ON
  e.job_id = j.job_id;

-- Q5 — Jobs with no employees
-- Using RIGHT JOIN, find jobs that have no employees currently assigned.
-- Return: job_id, job_title

SELECT
  j.job_id,
  j.job_title
FROM
  employees e
RIGHT JOIN
  jobs j
ON
  e.job_id = j.job_id
WHERE
  e.job_id IS NULL;

-- Q6 — All locations and departments
-- Display every location, including locations that don't have a department.
-- Return: location_id, city, department_id, department_name
-- Use departments RIGHT JOIN locations.

SELECT
  l.location_id,
  l.city,
  d.department_id,
  d.department_name
FROM
  departments d
RIGHT JOIN
  locations l
ON
  d.location_id = l.location_id;

-- Q7 ⭐ — Compare RIGHT JOIN with LEFT JOIN
-- Write the same logical query twice:
-- A. Using RIGHT JOIN
-- B. Using LEFT JOIN
-- Requirement: Display every department and its employees, including departments with no employees.
-- This is specifically to understand that RIGHT JOIN can usually be rewritten as LEFT JOIN by reversing the table order.

-- A. Using RIGHT JOIN

SELECT
  d.department_id,
  d.department_name,
  e.employee_id,
  e.first_name
FROM
  employees e
RIGHT JOIN
  departments d
ON
  e.department_id = d.department_id;

-- B. Using LEFT JOIN

SELECT
  d.department_id,
  d.department_name,
  e.employee_id,
  e.first_name
FROM
  departments d
LEFT JOIN
  employees e
ON
  e.department_id = d.department_id;

-- Q8 🔥 — All jobs with employee count
-- Display every job, including jobs with zero employees: job_id, job_title, employee count
-- Use RIGHT JOIN + GROUP BY.

SELECT
  j.job_id,
  j.job_title,
  COUNT(e.employee_id) AS "Employee Count"
FROM
  employees e
RIGHT JOIN
  jobs j
ON
  e.job_id = j.job_id
GROUP BY
  j.job_id,
  j.job_title;

-- Q9 ⭐ — Filter while preserving right-side rows
-- Display every job, but only match employees whose salary is greater than 10,000.
-- Return: job_id, job_title, employee_id, first_name, salary
-- Important: Think about whether salary > 10000 belongs in ON or WHERE.

SELECT
  j.job_id,
  j.job_title,
  e.employee_id,
  e.first_name,
  e.salary
FROM
  employees e
RIGHT JOIN
  jobs j
ON
  e.job_id = j.job_id AND e.salary > 10000;

-- Q10 🔥 Final challenge
-- Display every location and the departments located there, including locations with no departments.
-- Then display: location_id, city, department_name, employee count
-- You'll need: employees → departments → locations and appropriate RIGHT/LEFT JOIN logic.

SELECT
  l.location_id,
  l.city,
  d.department_name,
  COUNT(e.employee_id) AS "Employee Count"
FROM
  departments d
RIGHT JOIN
  locations l
ON
  d.location_id = l.location_id
LEFT JOIN
  employees e
ON
  d.department_id = e.department_id
GROUP BY
  l.location_id,
  l.city,
  d.department_name;

-- FULL OUTER JOIN.

-- Q1 Display: employee_id, first_name, department_id, department_name
-- Use FULL OUTER JOIN between employees and departments.

SELECT
  e.employee_id,
  e.first_name,
  e.department_id,
  d.department_name
FROM
  employees e
FULL JOIN
  departments d
ON
  e.department_id = d.department_id;

-- Q2 Display all departments and employees, including departments with no employees.

SELECT
  e.employee_id, e.first_name, e.last_name, e.phone_number, e.hire_date, e.email, e.job_id, e.salary, e.commission_pct, e.manager_id,
  d.department_id, d.department_name, d.location_id
FROM
  employees e
FULL JOIN
  departments d
ON
  d.department_id = e.department_id;

-- 2nd APPROACH

SELECT
  e.*, d.*
FROM
  employees e
FULL JOIN
  departments d
ON
  e.department_id = d.department_id;

-- Q3 ⭐ Find departments that have no employees, using FULL OUTER JOIN.

SELECT
  d.department_id, d.department_name
FROM
  departments d
FULL JOIN
  employees e
ON
  d.department_id = e.department_id
WHERE
  e.department_id IS NULL;

-- Q4 Display all jobs and employees, including jobs with no employees.

SELECT
  j.*,
  e.*
FROM
  employees e
FULL JOIN
  jobs j
ON
  e.job_id = j.job_id;

-- Q5 ⭐ Display all locations and departments, including locations with no departments.

SELECT
  l.*,
  d.*
FROM
  departments d
FULL JOIN
  locations l
ON
  d.location_id = l.location_id;

-- Q6 🔥 Using employees and departments, display: employee ID, employee name, employee department, department name
-- Include unmatched rows from both tables.

SELECT
  e.employee_id,
  e.first_name,
  e.department_id,
  d.department_name
FROM
  employees e
FULL JOIN
  departments d
ON
  e.department_id = d.department_id;

-- Q7. Count employees for every department, including departments with zero employees.

SELECT
  d.department_id,
  d.department_name,
  COUNT(e.employee_id) AS "Employee Count"
FROM
  departments d
FULL JOIN
  employees e
ON
  d.department_id = e.department_id
GROUP BY
  d.department_id,
  d.department_name;

-- Q8 ⭐ Using FULL OUTER JOIN, identify rows that exist only on the employee side or only on the department side.

SELECT
  e.employee_id,
  e.first_name,
  e.department_id,
  d.department_name
FROM
  employees e
FULL JOIN
  departments d
ON
  e.department_id = d.department_id
WHERE
  e.department_id IS NULL OR d.department_id IS NULL;

-- Q9 🔥 Display every department and its employees, but only match employees whose salary is greater than 10000. Preserve unmatched departments.

SELECT
  d.department_id,
  d.department_name,
  e.employee_id,
  e.first_name,
  e.salary
FROM
  departments d
FULL JOIN
  employees e
ON
  d.department_id = e.department_id AND e.salary > 10000;

-- Q10 ⭐ Final Challenge
-- Using employees → departments → locations, display: location_id, city, department_name, employee count
-- Preserve locations even when they have no departments and departments even when they have no employees.

SELECT
  l.location_id,
  l.city,
  d.department_name,
  COUNT(e.employee_id) AS "Employee Count"
FROM
  locations l
FULL JOIN
  departments d
ON
  l.location_id = d.location_id
LEFT JOIN
  employees e
ON
  d.department_id = e.department_id
GROUP BY
  l.location_id,
  l.city,
  d.department_name;
