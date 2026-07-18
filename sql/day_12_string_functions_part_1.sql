-- UPPER()

SELECT
  first_name,
  UPPER(first_name) AS upper_name
FROM
  employees;

-- LOWER()

SELECT
  email,
  LOWER(email) AS lower_email
FROM
  employees;

-- INITCAP()

SELECT
  email,
  INITCAP(email) AS initcap_email
FROM
  employees;

-- LENGTH()

SELECT
  first_name,
  LENGTH(first_name) AS length
FROM
  employees;

-- Output Prediction

SELECT
  first_name,
  UPPER(first_name),
  LOWER(first_name),
  INITCAP(first_name),
  LENGTH(first_name)
FROM
  employees
WHERE
  department_id = 90;

-- HR Schema Practice
-- Display:
-- first_name
-- UPPER(first_name)

SELECT
  first_name,
  UPPER(first_name) AS upper_firstname
FROM
  employees;

-- Display:
-- last_name
-- LOWER(last_name)

SELECT
  last_name,
  LOWER(last_name) AS lower_lastname
FROM
  employees;

-- Display:
-- first_name
-- INITCAP(first_name)

SELECT
  first_name,
  INITCAP(first_name) AS initcap_firstname
FROM
  employees;

-- Display:
-- first_name
-- LENGTH(first_name)
-- Sort by the length in descending order.

SELECT
  first_name,
  LENGTH(first_name) as length
FROM
  employees
ORDER BY
  length DESC;

-- Display:
-- email
-- LOWER(email)

SELECT
  email,
  LOWER(email) AS lower_email
FROM
  employees;

-- Display employees whose first name has more than 5 characters.

SELECT
  first_name,
  LENGTH(first_name) AS length_of_firstname
FROM
  employees
WHERE
  LENGTH(first_name) > 5;