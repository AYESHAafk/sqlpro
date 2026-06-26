import sqlite3
import pandas as pd

conn=sqlite3.connect(r"database.sqlite")
tables = pd.read_sql("""SELECT *
FROM sqlite_master
WHERE type='table';""", conn)

JOIN1=pd.read_sql("""SELECT c.Country_Id, c.Country_Name, ci.City_Name
                  FROM country c
                  INNER JOIN city ci
                  ON c.Country_Id==ci.Country_id""",conn)
print(JOIN1)

JOIN2=pd.read_sql("""SELECT c.Player_Id,c.Player_Name,ci.Man_of_the_Series
                  FROM player c
                  LEFT JOIN season ci
                  ON c.Player_Id==ci.Man_of_the_Series """,conn)
print(JOIN2)

JOIN3=pd.read_sql("""SELECT c.Country_Id, c.Country_Name, ci.City_Name
                  FROM country c
                  CROSS JOIN city ci""",conn)
print(JOIN3)

UN=pd.read_sql("""
SELECT Player_Name
FROM player
UNION
SELECT Team_Name
FROM team""",conn)
print(UN)