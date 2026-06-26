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

seasonid=int(input("enter:"))
query="""
SELECT AVG(Win_Margin),Match_Winner
FROM Match
WHERE Season_Id= ?
GROUP BY Match_Winner
ORDER BY AVG(Win_Margin);"""

r1=pd.read_sql(query,conn,params=(seasonid,))
print(r1)

se1=int(input("enter:"))
se2=int(input("enter:"))

query2="""
SELECT COUNT(DISTINCT Venue_Id)
FROM Match
WHERE Season_Id IN(?,?);"""
r2=pd.read_sql(query2,conn,params=(se1,se2))
print(r2)

seasons=[8,9]
placeholders = ",".join(["?"] * len(seasons))
query3=f"""
SELECT COUNT(DISTINCT Venue_Id)
FROM Match
WHERE Season_Id IN ({placeholders});
"""
r3=pd.read_sql(query3,conn,params=seasons)
print(r3)