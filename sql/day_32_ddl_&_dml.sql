-- DDL & DML

-- Q1 — INSERT
-- Create a new employee record in a temporary practice table with these columns:
-- employee_id = 999
-- first_name = 'Test'
-- last_name = 'User'
-- salary = 5000
-- Write the INSERT statement.

INSERT INTO employees_temp (employee_id, first_name, last_name, salary)
VALUES (999, 'Test', 'User', 5000);

-- Q2 — UPDATE
-- Increase the salary of employee 101 by 10%.
-- Write the UPDATE statement.

UPDATE employees
SET salary = salary + (salary * .10)
WHERE employee_id = 101;

-- Q3 — DELETE
-- Delete employee 999 from the practice table created in Q1.
-- Write the DELETE statement.

DELETE FROM employees_temp
WHERE employee_id = 999;

-- Q4 — ALTER TABLE
-- Create a temporary table:

CREATE TABLE practice_employee (
    employee_id NUMBER,
    first_name VARCHAR2(30)
);

-- Then add a salary column of type NUMBER(8,2) using ALTER TABLE.

ALTER TABLE practice_employee
ADD (salary NUMBER(8,2));

SELECT
  *
FROM
  practice_employee;

-- Q5 — TRUNCATE
-- Suppose practice_employee contains several rows.
-- Write the statement that removes all rows while keeping the table structure.

TRUNCATE TABLE practice_employee;

-- Q6 — DROP
-- Write the statement that completely removes the practice_employee table.

DROP TABLE practice_employee;
