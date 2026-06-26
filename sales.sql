CREATE TABLE sales(
    SNO TEXT PRIMARY KEY,
    SNAME TEXT,
    STATUS INTEGER,
    CITY TEXT
);

INSERT INTO sales(SNO,SNAME,STATUS,CITY) VALUES
("s1","Smith",20,'Lomdon'),
("s2","sara",10,'Paris'),
("s3","Sumayya",30,'Karachi'),
("s4","Anaya",20,'karachi'),
("s5","Aiza",10,'islamabad'),
("s6","Fatima",10,'Lomdon');

SELECT * FROM sales;

SELECT SNAME FROM sales;
SELECT SNAME, CITY FROM sales;

CREATE TABLE IF NOT EXISTS Orders(
Order_NO TEXT PRIMARY KEY,
Purch_amt REAL,
Order_Date TEXT,
Customer_id TEXT,
Salesman_id TEXT
);

INSERT INTO Orders(Order_NO,Purch_amt,Order_Date,Customer_id,Salesman_id) VALUES
("101",370.45,"2026-3-5",'3005','4001'),
("102",374.0,"2026-3-5",'3006','4002'),
("103",370.4,"2026-3-5",'3007','4003'),
("104",354.45,"2026-3-5",'3005','4004'),
("105",370.45,"2026-3-5",'3008','4005'),
("106",370.76,"2026-3-5",'3009','4006');

SELECT * FROM Orders