-- SUBSTR() means substring

SELECT
  first_name,
  SUBSTR(first_name, 1, 3) AS "First_Three_Letters"
FROM
  employees
ORDER BY
  employee_id;

-- INSTR() means instring

SELECT
  email,
  INSTR(email, 'I') AS "Position of the Letter"
FROM
  employees
ORDER BY
  employee_id;

-- REPLACE()

SELECT
  REPLACE('Data Analyst', 'Analyst', 'Engineer') AS "New String"
FROM
  Dual;

-- TRIM()

SELECT
  TRIM('    Ganesh    ') AS "Original Length"
FROM
  Dual;

-- LTRIM()

SELECT
  LTRIM('      Structured Query Language') AS "SQL"
FROM
  Dual;

-- RTRIM()

SELECT
  RTRIM('Python Programmig         ') AS "Python"
FROM
  Dual;

-- CONCAT()

SELECT
  LOWER(CONCAT(first_name, last_name)) AS "Combined Name"
FROM
  employees
ORDER BY
  employee_id;

-- Oracle Concatenation Operator (||)

SELECT
  first_name || ' ' || last_name AS "Full Name"
FROM
  employees
ORDER BY
  employee_id;

SELECT
  LOWER(first_name || '_' || last_name) AS user_name
FROM
  employees
ORDER BY
  employee_id;

SELECT
  'Hello, I am ' || first_name || ' ' || last_name || ', and I serve as the ' || job_id || ' of the company, working in Department ' || department_id || ', and earn a salary of ' || salary || '.' AS "Introduction"
FROM
  employees
-- WHERE
--   department_id = 50
ORDER BY
  employee_id;

-- HR Schema Practice (No Answers)
-- Display first_name and the first three characters of first_name.

SELECT
  first_name,
  SUBSTR(first_name, 1, 3) AS "First Three Characters"
FROM
  employees;

-- Display email and the position of the letter 'A' in each email.

SELECT
  email,
  INSTR(email, 'A') AS "Position of the Letter"
FROM
  employees;

-- Display job_id after replacing _ with a space.

SELECT
  job_id,
  REPLACE(job_id, '_', ' ') AS "New Job ID"
FROM
  employees;

-- Display first_name and last_name as a single column called full_name using ||

SELECT
  first_name || last_name AS full_name
FROM
  employees;

-- Display employees whose first three letters are "Ste".

SELECT
  *
FROM
  employees
WHERE
  SUBSTR(first_name, 1, 3) = 'Ste';

-- Display the full name in the format: King, Steven

SELECT
  last_name || ', ' || first_name AS "full name"
FROM
  employees;

-- Level 1 — Basic Logic
-- Display:
-- first_name
-- The first 2 characters of first_name
-- Name the second column:
-- initials

SELECT
  first_name,
  SUBSTR(first_name, 1, 2) AS initials
FROM
  employees;

-- Display employees whose first name starts with "A".
-- Restriction: Do not use LIKE.

SELECT
  *
FROM
  employees
WHERE
  SUBSTR(first_name, 1, 1) = 'A';

-- Display employees whose last name begins with "K".
-- Do not use LIKE.

SELECT
  *
FROM
  employees
WHERE
  SUBSTR(last_name, 1, 1) = 'K';

-- Display:
-- job_id
-- The first two characters of job_id

SELECT
  job_id,
  SUBSTR(job_id, 1, 2) AS job_code
FROM
  employees;

SELECT
  job_id,
  SUBSTR(job_id, 1, INSTR(job_id, '_')-1) AS job_code
FROM
  employees;

-- Display employees whose job_id starts with "SA".
-- Do not use LIKE.

SELECT
  *
FROM
  employees
WHERE
  SUBSTR(job_id, 1, 2) = 'SA';

-- Level 2 — INSTR() Thinking
-- Display:
-- email
-- Position of the letter 'A'
-- Only display rows where 'A' actually exists in the email.

SELECT
  email,
  INSTR(email, 'A') AS A_placed_at_postion
FROM
  employees
WHERE
  INSTR(email, 'A') > 0;

-- Display employees whose job_id contains an underscore (_).
-- Use INSTR().

SELECT
  *
FROM
  employees
WHERE
  -- SUBSTR(job_id, INSTR(job_id, '_'), 1) IN job_id
  INSTR(job_id, '_') > 0;

-- Display:
-- job_id
-- Position of _
-- Sort by the position in ascending order.

SELECT
  job_id,
  INSTR(job_id, '_') AS "POSITION OF _"
FROM
  employees
ORDER BY
  "POSITION OF _" ASC;

-- Display employees whose first_name contains the letter 'e'.
-- Do not use LIKE.

SELECT
  *
FROM
  employees
WHERE
  INSTR(first_name, 'e') > 0;

-- Display employees whose last_name contains the letter 'o'.
-- Again,
-- No LIKE.

SELECT
  *
FROM
  employees
WHERE
  INSTR(last_name, 'o') > 0;

-- Level 3 — Combine SUBSTR() + INSTR()
-- Display:
-- first_name
-- First character
-- Length of the first name
-- Sort by the first character.

SELECT
  first_name,
  SUBSTR(first_name, 1, 1) AS first_character,
  LENGTH(first_name) AS length_of_firstname
FROM
  employees
ORDER BY
  first_character;

-- Display employees whose first character is the same as the last character.
-- Hint:
-- Think about combining:
-- SUBSTR()
-- LENGTH()

SELECT
  *
FROM
  employees
WHERE
  LOWER(SUBSTR(first_name, 1, 1)) = SUBSTR(first_name, -1, 1);

-- Display employees whose email starts with S.
-- Do not use LIKE.

SELECT
  *
FROM
  employees
WHERE
  SUBSTR(email, 1, 1) = 'S';

SELECT
  *
FROM
  employees
WHERE
  INSTR(email, 'S') = 1;

-- Display:
-- job_id
-- Characters before the underscore

SELECT
  job_id,
  SUBSTR(job_id, 1, INSTR(job_id, '_') -1) AS "Character Before _"
FROM
  employees;

-- Display:
-- job_id
-- Characters after the underscore

SELECT
  job_id,
  SUBSTR(job_id, INSTR(job_id, '_') +1) AS "Character After _"
FROM
  employees;

-- Level 4 — Interview Style
-- Find employees whose first name ends with "n".
-- Restriction:
-- No LIKE.

SELECT
  *
FROM
  employees
WHERE
  SUBSTR(first_name, -1) = 'n';

SELECT
  *
FROM
  employees
WHERE
  SUBSTR(first_name, LENGTH(first_name), 1) = 'n';

-- Find employees whose email starts with the same letter as their first name.
-- Think carefully.

SELECT
  *
FROM
  employees
WHERE
  SUBSTR(email, 1, 1) = SUBSTR(first_name, 1, 1);

-- Display:
-- Full name
-- First three letters of first name
-- Position of 'a' in first name

SELECT
  first_name || ' ' || last_name AS "Full Name",
  SUBSTR(first_name, 1, 3) AS "First 3 Characters",
  INSTR(first_name, 'a') AS "Position Of a"
FROM
  employees;

-- Display employees whose second character of the first name is 'e'.

SELECT
  *
FROM
  employees
WHERE
  SUBSTR(first_name, 2, 1) = 'e';

-- Without using LIKE, find employees whose first name starts with S and ends with n.

SELECT
  *
FROM
  employees
WHERE
  SUBSTR(first_name, 1, 1) = 'S'
  AND
  SUBSTR(first_name, -1) = 'n';
