-- Lesson: Introduction to Databases & SQL (Comprehensive SQL, module 1, lesson 1)
-- https://www.stratascratch.com/learn/comprehensive-sql/introduction-to-databases-and-sql
-- My solutions to the lesson exercises (checked on StrataScratch with "Check Solution").

-- Exercise 1: Select Employee Names (table: techcorp_workforce)
-- get employees' first and last names
SELECT
    first_name,
    last_name
FROM techcorp_workforce;

-- Exercise 2: Select All Columns (table: techcorp_workforce)
SELECT
  *
FROM techcorp_workforce;

-- Exercise 3: Explore Restaurant Health Inspections (table: los_angeles_restaurant_health_inspections)
SELECT
    facility_name,
    score,
    grade
FROM los_angeles_restaurant_health_inspections;
