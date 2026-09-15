-- LAG() & LEAD()

-- LAG()
-- example:

SELECT
  employee_id,
  first_name,
  salary,
  LAG(salary) OVER (
    ORDER BY salary DESC
  ) AS previous_salary
FROM
  employees;

-- Q1. Display every employee with their salary and the salary of the previous employee according to employee_id.
-- Return: employee_id, first_name, salary, previous_salary

SELECT
  employee_id,
  first_name,
  salary,
  LAG(salary) OVER (
    ORDER BY employee_id
  ) AS previous_salary
FROM
  employees;

-- Q2. Display every employee with their hire_date and the hire date of the employee hired immediately before them.
-- Order by hire_date.
-- Return: employee_id, first_name, hire_date, previous_hire_date

SELECT
  employee_id,
  first_name,
  hire_date,
  LAG(hire_date) OVER (
    ORDER BY hire_date
  ) AS previous_hire_date
FROM
  employees;

-- Q3. Display every employee with their salary and the previous salary according to employee_id, then calculate the difference:
-- current salary - previous salary
-- Return:employee_id, first_name, salary, previous_salary, salary_difference

SELECT
  employee_id,
  first_name,
  salary,
  LAG(salary) OVER (
    ORDER BY employee_id
  ) AS previous_salary,
  salary - LAG(salary) OVER (
    ORDER BY employee_id
  ) AS salary_difference
FROM
  employees;

-- Q4. Within each department, display employees ordered by salary from lowest to highest, along with the salary of the previous employee in that department.
-- Return: employee_id, first_name, department_id, salary, previous_department_salary

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  LAG(salary) OVER (
    PARTITION BY department_id
    ORDER BY salary ASC
  ) AS previous_department_salary
FROM
  employees;

-- Q5. 🔥 Within each department, calculate the difference between an employee's salary and the previous salary in that department, when employees are ordered by salary from lowest to highest.
-- Return: employee_id, first_name, department_id, salary, previous_salary, salary_difference

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  LAG(salary) OVER (
    PARTITION BY department_id
    ORDER BY salary ASC
  ) AS previous_salary,
  salary - LAG(salary) OVER (
    PARTITION BY department_id
    ORDER BY salary ASC
  ) AS salary_difference
FROM
  employees;

-- Q6. Find employees whose salary is higher than the previous employee's salary, when employees are ordered by employee_id.
-- Return: employee_id, first_name, salary, previous_salary
-- Hint: First generate previous_salary with LAG(), then filter it using the same subquery pattern you learned with ROW_NUMBER().

SELECT
  employee_id,
  first_name,
  salary,
  previous_salary
FROM
  (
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
WHERE
  salary > previous_salary;

-- Q7 🔥 Within each department, find employees whose salary is higher than the previous employee's salary, when ordered by salary from lowest to highest.
-- Return: employee_id, first_name, department_id, salary, previous_salary

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  previous_salary
FROM
  (
    SELECT
      employee_id,
      first_name,
      department_id,
      salary,
      LAG(salary) OVER (
        PARTITION BY department_id
        ORDER BY salary ASC
      ) AS previous_salary
    FROM
      employees
  )
WHERE
  salary > previous_salary;

-- Q8 — Final Challenge
-- For every employee, display: employee_id, first_name, hire_date, salary, previous_employee_hire_date, days_since_previous_hire
-- Order employees by hire_date.
-- For days_since_previous_hire, calculate the difference between the current hire_date and the previous employee's hire_date.

SELECT
  employee_id,
  first_name,
  hire_date,
  salary,
  LAG(hire_date) OVER (
    ORDER BY hire_date
  ) AS previous_employee_hire_date,
  hire_date - LAG(hire_date) OVER (
    ORDER BY hire_date
  ) AS days_since_previous_hire
FROM
  employees;

-- LEAD()

-- Q1 Display every employee with: employee_id, first_name, salary, salary of the next employee according to employee_id
-- Return: employee_id, first_name, salary, next_salary

SELECT
  employee_id,
  first_name,
  salary,
  LEAD(salary) OVER (
    ORDER BY employee_id
  ) AS next_salary
FROM
  employees;

-- Q2 Display every employee with: employee_id, first_name, hire_date, hire date of the next employee hired
-- Order the sequence by hire_date.
-- Return: employee_id, first_name, hire_date, next_hire_date

SELECT
  employee_id,
  first_name,
  hire_date,
  LEAD(hire_date) OVER (
    ORDER BY hire_date
  ) AS next_hire_date
FROM
  employees;

-- Q3 Display every employee with: employee_id, first_name, salary, next_salary, difference between the current salary and next salary
-- Calculate: salary_difference = salary - next_salary

SELECT
  employee_id,
  first_name,
  salary,
  next_salary,
  salary - next_salary AS salary_difference
FROM
  (
    SELECT
      employee_id,
      first_name,
      salary,
      LEAD(salary) OVER (
        ORDER BY employee_id
      ) AS next_salary
    FROM
      employees
);

-- Q4. Within each department, display employees ordered by salary from lowest to highest, along with the salary of the next employee in that department.
-- Return: employee_id, first_name, department_id, salary, next_department_salary

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  LEAD(salary) OVER (
    PARTITION BY department_id
    ORDER BY salary ASC
  ) next_department_salary
FROM
  employees;

-- Q5 🔥 Within each department, calculate the difference between the current employee's salary and the next employee's salary, when employees are ordered by salary from lowest to highest.
-- Return: employee_id, first_name, department_id, salary, next_salary, salary_difference

SELECT
  employee_id,
  first_name,
  department_id,
  salary,
  next_salary,
  salary - next_salary AS salary_difference
FROM
  (
    SELECT
      employee_id,
      first_name,
      department_id,
      salary,
      LEAD(salary) OVER (
        PARTITION BY department_id
        ORDER BY salary
      ) AS next_salary
    FROM
      employees
);
