-- SQL Constraints — Practical & Interview-Focused

-- Q1 — Primary Key
-- Create a table named practice_employee with:
-- - employee_id → NUMBER, primary key
-- - first_name → VARCHAR2(30)
-- - salary → NUMBER(8,2)

CREATE TABLE practice_employee (
  employee_id NUMBER
    CONSTRAINT pk_practice_employee PRIMARY KEY,
    first_name VARCHAR2(30),
    salary NUMBER(8, 2)
)

-- Q2 — NOT NULL
-- Create a table named practice_department with:
-- - department_id → NUMBER, primary key
-- - department_name → VARCHAR2(30), NOT NULL

CREATE TABLE practice_department (
  department_id NUMBER
    CONSTRAINT pk_practice_department PRIMARY KEY,
    department_name VARCHAR2(30) NOT NULL
)

-- Q3 — UNIQUE
-- Modify practice_employee so that first_name must be unique.
-- Write the ALTER TABLE statement to add the appropriate constraint.

ALTER TABLE practice_employee
  ADD CONSTRAINT uq_practice_employee_name UNIQUE (first_name);

-- Q4 — CHECK
-- Modify practice_employee so that salary must be greater than 0.
-- Add a CHECK constraint with the name:
-- chk_emp_salary

ALTER TABLE practice_employee
  ADD CONSTRAINT chk_emp_salary CHECK (salary > 0);

-- Q5 — Foreign Key
-- Add a department_id column to practice_employee.
-- Then create a foreign-key constraint named: fk_emp_department
-- that references: practice_department(department_id)

ALTER TABLE practice_employee
  ADD (department_id NUMBER);

ALTER TABLE practice_employee
  ADD CONSTRAINT fk_emp_department FOREIGN KEY (department_id)
  REFERENCES practice_department(department_id);

-- Q6 — Test Constraint Behavior
-- Assume the tables and constraints from Q1–Q5 exist.
-- Write SQL statements that attempt to:
-- 1. Insert two employees with the same employee_id.
-- 2. Insert an employee with salary = -1000.
-- 3. Insert an employee whose department_id does not exist in practice_department.
-- 4. Insert an employee with department_id = NULL.
-- For each case, state whether Oracle should accept or reject the operation.

-- 1.
INSERT INTO practice_employee
(employee_id, first_name, last_name, salary)
VALUES (999, 'Test', 'User', 5000);

INSERT INTO practice_employee
(employee_id, first_name, last_name, salary)
VALUES (999, 'Duplicate', 'User', 6000);

-- Should be rejected due to primary key constraint.

-- 2.
INSERT INTO practice_employee (employee_id, first_name, last_name, salary)
VALUES (1000, 'Negative', 'Salary', -1000); -- Should be rejected

-- 3.
INSERT INTO practice_employee (employee_id, first_name, last_name, salary, department_id)
VALUES (1001, 'Nonexistent', 'Department', 4000, 999); -- Should be rejected due to foreign key constraint.

-- 4.
INSERT INTO practice_employee (employee_id, first_name, last_name, salary, department_id)
VALUES (1002, 'Null', 'Department', 4000, NULL); -- Should be accepted since foreign key allows NULLs.

-- Q7 — 🔥 Primary Key vs Unique
-- Consider:
-- employee_id NUMBER PRIMARY KEY,
-- email       VARCHAR2(100) UNIQUE
-- Explain:
-- 1. Can employee_id contain NULL?
-- 2. Can email contain NULL in Oracle?
-- 3. Can either column contain duplicate values?

-- 1. employee_id cannot contain NULL because it is a primary key, which enforces uniqueness and non-nullability.
-- 2. email can contain NULL in Oracle, and multiple NULL values are allowed because NULLs are not considered equal.
-- 3.
-- employee_id cannot contain duplicate values because it is a primary key.
-- email cannot contain duplicate values because it is a UNIQUE constraint.

-- Q8 — Interview Challenge
-- Suppose:
-- departments
--     department_id → PRIMARY KEY

-- employees
--     department_id → FOREIGN KEY
-- Can an employee have:
-- department_id = NULL
-- even though department_id is a foreign key?
-- Explain why.

-- Yes, an employee can have department_id = NULL even though it is a foreign key.
-- In Oracle, foreign key constraints allow NULL values, meaning that the relationship is optional.
-- A NULL value indicates that the employee is not assigned to any department.
