-- COMMIT, SAVEPOINT, ROLLBACK, and ROLLBACK TO SAVEPOINT are all commands used in Oracle SQL to manage transactions.

-- Q1 — ROLLBACK
-- Increase the salary of employee 101 by 1000.
-- Then:
-- 1. Display employee 101's salary.
-- 2. ROLLBACK the transaction.
-- 3. Display the salary again.
-- Goal: Verify that the salary returns to its original value.

UPDATE employees
SET salary = salary + 1000
WHERE employee_id = 101;

SELECT
  *
FROM
  employees
WHERE
  employee_id = 101;

ROLLBACK;

-- Q2 — COMMIT
-- Increase the salary of employee 102 by 500.
-- Then:
-- 1. COMMIT the change.
-- 2. Explain what happens to the change after the COMMIT.
-- If you want to restore the original HR data afterward, you can run a separate UPDATE and COMMIT.

UPDATE employees
SET salary = salary + 500
WHERE employee_id = 102;

SELECT
  *
FROM
  employees
WHERE
  employee_id = 102;

COMMIT;

-- After Committing the changes salary of the employee gets updated by 500.

UPDATE employees
SET salary = salary - 500
WHERE employee_id = 102;

COMMIT;

-- Q3 — SAVEPOINT
-- Perform these operations in one transaction:
-- 1. Increase employee 103's salary by 500.
-- 2. Create a savepoint named sp_salary.
-- 3. Increase employee 104's salary by 1000.
-- 4. ROLLBACK TO sp_salary.
-- Then query employees 103 and 104.
-- Expected concept:
-- - Employee 103 → first change remains.
-- - Employee 104 → second change is undone.
-- Finally, ROLLBACK the entire transaction to restore the database.

UPDATE employees
SET salary = salary + 500
WHERE employee_id = 103;

SAVEPOINT sp_salary;

UPDATE employees
SET salary = salary + 1000
WHERE employee_id = 104;

ROLLBACK TO sp_salary;

SELECT
  *
FROM
  employees
WHERE
  employee_id IN (103, 104);

ROLLBACK;

-- Q4 — Multiple Savepoints 🔥
-- Perform:
-- Employee 105 → salary +500
-- SAVEPOINT sp1

-- Employee 106 → salary +1000
-- SAVEPOINT sp2

-- Employee 107 → salary +1500
-- Then:
-- ROLLBACK TO sp2;
-- Which employees' salary changes should remain?
-- Then:
-- ROLLBACK;
-- What happens to all three changes?

UPDATE employees
SET salary = salary + 500
WHERE employee_id = 105;

SAVEPOINT sp1;

UPDATE employees
SET salary = salary + 1000
WHERE employee_id = 106;

SAVEPOINT sp2;

UPDATE employees
SET salary = salary + 1500
WHERE employee_id = 107;

ROLLBACK TO sp2;

SELECT
  *
FROM
  employees
WHERE
  employee_id in (105, 106, 107);

ROLLBACK;

-- Salaries of employee_id 105 and 106 should remain. After executing ROLLBACK salaries salaries go to their original form.

-- Q5 — Interview Scenario
-- Consider:

UPDATE employees
SET salary = salary + 500
WHERE employee_id = 108;

SAVEPOINT sp1;

UPDATE employees
SET salary = salary + 1000
WHERE employee_id = 109;

ROLLBACK TO sp1;

COMMIT;

-- Answer:
-- 1. Is employee 108's change committed?
-- 2. Is employee 109's change committed?
-- 3. Can you ROLLBACK employee 108's change after the final COMMIT?

-- 1. Yes, employee 108's change is committed because it was made before the SAVEPOINT and was not rolled back.
-- 2. No, employee 109's change is not committed because it was rolled back to the SAVEPOINT before the final COMMIT.
-- 3. No, you cannot ROLLBACK employee 108's change after the final COMMIT because once a transaction is committed, it cannot be undone.

-- Q6 — Conceptual Interview Question
-- What's the difference between:
-- COMMIT;
-- and
-- ROLLBACK;
-- Give me the answer as you would explain it in an interview.

-- After executing COMMIT we cannot ROLLBACK. And after executing ROLLBACK it undoes uncommitted changes.

-- Q7 — 🔥 DDL + Transaction Challenge
-- Suppose you execute:

UPDATE employees
SET salary = salary + 500
WHERE employee_id = 110;

CREATE TABLE test_table (
    id NUMBER
);

ROLLBACK;

-- Would the salary update necessarily be undone in Oracle?

-- Yes, the salary update will be undone because it's been not committed.