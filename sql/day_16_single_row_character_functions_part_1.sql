-- Single-Row Character Functions
-- Topics - UPPER(), LOWER() and INITCAP() 

-- HR Schema Practice
-- Q1 Display: Employee ID, First Name, UPPER(first_name)

SELECT
  employee_id AS "Employee ID",
  first_name AS "First Name",
  UPPER(first_name) AS "Upper First Name"
FROM
  employees;

-- Q2 Display: Employee ID, Last Name, LOWER(last_name)

SELECT
  employee_id AS "Employee ID",
  last_name AS "Last Name",
  LOWER(last_name) AS "Lower Last Name"
FROM
  employees;

-- Q3 Display: Employee ID, Email, LOWER(email)

SELECT
  employee_id AS "Employee ID",
  email AS "Email",
  LOWER(email) AS "Lower Email"
FROM
  employees;

-- Q4 Display: Employee ID, First Name, INITCAP(first_name)

SELECT
  employee_id AS "Employee ID",
  first_name AS "First Name",
  INITCAP(first_name) AS "Initcap First Name"
FROM
  employees;

-- Find employees whose first name is Steven, regardless of how it is stored.

SELECT
  *
FROM
  employees
WHERE
  UPPER(first_name) = 'STEVEN';

-- Correction Lesson

SELECT
  INITCAP('oracle') || ' ' || UPPER('sql') || ' ' || INITCAP('developer') AS "Oracle SQL Developer"
FROM
  DUAL;

-- Q1 Display: Employee ID, First Name, Length of First Name

SELECT
  employee_id AS "Employee ID",
  first_name AS "First Name",
  LENGTH(first_name) AS "Length of First Name"
FROM
  employees;

-- Q2 Display: Employee ID, Last Name, Length of Last Name

SELECT
  employee_id AS "Employee ID",
  last_name AS "Last Name",
  LENGTH(last_name) AS "Length of Last Name"
FROM
  employees;

-- Q3 Find employees whose first name has more than 5 characters.

SELECT
  *
FROM
  employees
WHERE
  LENGTH(first_name) > 5;

-- Q4 Find employees whose email contains exactly 6 characters.

SELECT
  *
FROM
  employees
WHERE
  LENGTH(email) = 6;

-- Q5 Display: First Name, Last Name, Length of First Name, Length of Last Name

SELECT
  first_name AS "First Name",
  last_name AS "Last Name",
  LENGTH(first_name) AS "Length of First Name",
  LENGTH(last_name) AS "Length of Last Name"
FROM
  employees;