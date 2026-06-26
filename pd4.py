import sqlite3
import pandas as pd

conn=sqlite3.connect(r"mydata.db")
conn.execute("""CREATE TABLE CLASS_10
             (SNO INT PRIMARY KEY,
             Roll_No INT NOT NULL,
             Name TEXT NOT NULL,
             AGE INT DEFAULT(15),
             GENDER TEXT NOT NULL,
             Email_Id TEXT NOT NULL,
             Contact_No INT UNIQUE);
             """)

print("Table created successfully")

query="""
INSERT INTO CLASS_10
(SNO,Roll_No,Name,AGE,GENDER,Email_Id,Contact_No)
VALUES(?,?,?,?,?,?,?)"""

Data=[
    (1,1,"Anaya",15,"Female","anaya@gmail.com",37534816),
    (2,2,"Josh",14,"male","josh@gmail.com",98743459),
    (3,3,"Fatima",14,"Female","fatima@gmail.com",75385108),
]

conn.executemany(query,Data)
conn.commit()
print("values inserted successfully")


tables = pd.read_sql("""SELECT *
FROM sqlite_master
WHERE type='table';""", conn)

print(tables)
team=pd.read_sql("""SELECT * FROM CLASS_10;""",conn)
print(team)