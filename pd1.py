import sqlite3
import pandas as pd

conn=sqlite3.connect(r"mydata.db")
df=pd.read_sql('SELECT * FROM Customer;',conn)

print(df)
print("firt rows")
print(df.head())

print("information")
print(df.info())

print("counting")
print(df["city"].value_counts())

london=df[df["city"]== 'london']
print(london)
print(df.sort_values(by='grade',ascending=False))
conn.close()