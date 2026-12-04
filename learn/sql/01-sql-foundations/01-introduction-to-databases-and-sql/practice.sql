-- Introduction to Databases & SQL
-- Lesson: https://www.stratascratch.com/learn/comprehensive-sql/introduction-to-databases-and-sql

-- =====================================================
-- Exercise 1: Select Employee Names
-- Task (my words): return each employee's first and last name.
-- Table: techcorp_workforce
-- =====================================================
-- get employees' first and last names
SELECT
    first_name,
    last_name
FROM techcorp_workforce;

-- =====================================================
-- Exercise 2: Select All Columns
-- Task (my words): return every column of the table with the * wildcard.
-- Table: techcorp_workforce
-- =====================================================
SELECT
  *
FROM techcorp_workforce;

-- =====================================================
-- Exercise 3: Explore Restaurant Health Inspections
-- Task (my words): return the facility name, score and grade of each inspection.
-- Table: los_angeles_restaurant_health_inspections
-- =====================================================
SELECT
    facility_name,
    score,
    grade
FROM los_angeles_restaurant_health_inspections;
