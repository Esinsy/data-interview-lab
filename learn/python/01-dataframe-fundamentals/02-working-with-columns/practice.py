# Working with Columns
# Lesson: https://www.stratascratch.com/learn/comprehensive-python/working-with-columns

# =====================================================
# Exercise 1: Rename Department and Salary
# Task (my words): show department and salary under new, readable column names.
# Table: techcorp_workforce
# =====================================================
# Solution shown by Claude (I asked for the answer).
import pandas as pd
techcorp_workforce[["department", "salary"]].rename(columns={"department": "Team", "salary": "Annual Pay"})

# =====================================================
# Exercise 2: Add a Daily Salary Column
# Task (my words): add a column with salary per day, then show name, salary and the new column.
# Table: techcorp_workforce
# =====================================================
# My code (from chat; the final selection still misses the salary column).
import pandas as pd

techcorp_workforce["daily_salary"] = techcorp_workforce["salary"] / 365
techcorp_workforce[["first_name", "daily_salary"]]

# =====================================================
# Exercise 3: Calculate a Salary Bonus
# Task (my words): add a column with salary plus the given bonus column and show it.
# Table: techcorp_workforce
# =====================================================
# TODO

# =====================================================
# Exercise 4: Build a Display Label
# Task (my words): build a 'name (department)' text column and show it with salary.
# Table: techcorp_workforce
# =====================================================
# TODO

# =====================================================
# Exercise 5: Select Order Details
# Task (my words): return only the order details column as a DataFrame.
# Table: orders
# =====================================================
# TODO

# =====================================================
# Exercise 6: Get Unique Order Details
# Task (my words): return each order detail once.
# Table: orders
# =====================================================
# TODO

# =====================================================
# Exercise 7: Unique Customer-Product Pairs
# Task (my words): return each customer and order-detail pair once.
# Table: orders
# =====================================================
# TODO

# =====================================================
# Exercise 8: Rename Inspection Columns
# Task (my words): show facility name and score, with score under a readable name.
# Table: los_angeles_restaurant_health_inspections
# =====================================================
# TODO

# =====================================================
# Exercise 9: Find Unique Grades
# Task (my words): return each grade value once.
# Table: los_angeles_restaurant_health_inspections
# =====================================================
# TODO
