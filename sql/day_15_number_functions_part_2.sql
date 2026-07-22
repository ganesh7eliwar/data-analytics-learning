/*
CEIL()
*/

-- Example 1

SELECT
  CEIL(15.1)
FROM
  DUAL;

-- Example 2

SELECT
  CEIL(15.9)
FROM
  DUAL;

-- Example 3

SELECT
  CEIL(15.0001)
FROM
  DUAL;

-- Example 4

SELECT
  CEIL(15.9999)
FROM
  DUAL;

-- Example 5

SELECT
  CEIL(15)
FROM
  DUAL;

SELECT
  first_name,
  commission_pct,
  CEIL(commission_pct) AS "CEILED Commission %"
FROM
  employees
WHERE
  commission_pct IS NOT NULL
ORDER BY
  first_name;

/*
FLOOR()
*/

-- Example 1

SELECT
  FLOOR(15.2)
FROM
  DUAL;

-- Example 2

SELECT
  FLOOR(15.999)
FROM
  DUAL;

-- Example 3

SELECT
  FLOOR(15)
FROM
  DUAL;

/*
Hands-On Practice (HR Schema)
Easy
Q1 Display: employee_id, salary, CEIL(salary / 1000) as Salary in Thousands (Rounded Up)
*/

SELECT
  employee_id,
  salary,
  CEIL(salary / 1000) AS "Salary In Thousands"
FROM
  employees;

/*
I observed that the salaries of employees 108 and 205 who has a salary of 12008.
After dividing their salary by 1000 salary will become 12.008 and the CEIL() fuction
will round it up to 13.

Q2
Display: employee_id, salary, FLOOR(salary / 1000) as Salary in Thousands (Rounded Down)
*/

SELECT
  employee_id,
  salary,
  FLOOR(salary / 1000) AS "Salary In Thousands"
FROM
  employees;

/*
And now for the same employees after dividing their salary by 1000 the salaries will be 12.008.
and after applying the FLOOR() function it will bring down to 12.
I observed only these employees because dividing all other employees salaries by 1000, returned a whole number.
But these employees have salary = 12008 and after dividing it by 1000 it gave a fractional value.

Q3
Display employees whose salary divided by 1000 rounds up to 6.
*/

SELECT
  *
FROM
  employees
WHERE
  CEIL(salary / 1000) = 6;

/*
Medium
Q4
Display: first_name, salary, CEIL(salary / 1000), FLOOR(salary / 1000) Compare both values side by side.
*/

SELECT
  first_name,
  salary,
  CEIL(salary / 1000),
  FLOOR(salary / 1000)
FROM
  employees;

/*
Suppose each project team can have 4 employees.
Display the total number of teams required using:
CEIL(COUNT(*) / 4)
*/

SELECT
  CEIL(COUNT(*) / 4) AS "Total Teams"
FROM
  employees;