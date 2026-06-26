import sqlite3
import pandas as pd

conn=sqlite3.connect(r"database.sqlite")

tables = pd.read_sql("""SELECT *

FROM sqlite_master

WHERE type='table';""", conn)

print(tables)
team=pd.read_sql("""SELECT * FROM Team;""",conn)

print(team)

match=pd.read_sql("""SELECT * FROM Match;""",conn)
print(match)

mi=pd.read_sql("""SELECT * FROM Match WHERE Match_Winner==7;""",conn)
print(mi)

mii=pd.read_sql("""SELECT * FROM Match WHERE Match_Winner==7 AND Season_Id IN (8,9);""",conn)
print(mii)

te=pd.read_sql("""SELECT * FROM Team WHERE Team_Name LIKE "De%";""",conn)
print(te)

min=pd.read_sql("""SELECT MIN(Win_Margin), MAX(Win_Margin) FROM Match ;""",conn)
print(min)