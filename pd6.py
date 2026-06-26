import sqlite3
import pandas as pd

conn=sqlite3.connect(r"database.sqlite")
tables = pd.read_sql("""SELECT *
FROM sqlite_master
WHERE type='table';""", conn)

q1=pd.read_sql("""SELECT Season_Id, Man_of_the_Series
               FROM Season
               WHERE Man_of_the_Series
               IN(SELECT Player_Id
               FROM Player
               WHERE Country_Name=1);""",conn)
print(q1)

q2=pd.read_sql("""
               SELECT Match_Id,Team_1,Team_2,Toss_winner,Match_Winner
               FROM Match
               WHERE Match_Winner IN(
               SELECT DISTINCT Team_1
               FROM Match
               WHERE Team_1=3 AND Season_Id=8)""",conn)
print(q2)

q3=pd.read_sql("""
               SELECT Match_Id,Runs_Scored as Total_Runs,Innings_No
               FROM Batsman_Scored
               WHERE Total_Runs > 5 AND Match_Id IN(
               SELECT Match_Id 
               FROM Match
               WHERE Season_Id=8)""",conn)
print(q3)

q4=pd.read_sql("""
               SELECT Match_Id,Runs_Scored,Innings_No
               FROM Batsman_Scored
               WHERE Innings_No=1 AND Runs_Scored>(SELECT AVG(Runs_Scored ) 
               FROM Batsman_Scored) """,conn)
print(q4)