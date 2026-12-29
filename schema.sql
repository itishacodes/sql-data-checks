-- Sample data with deliberate problems. No foreign keys, so bad rows can be loaded.
CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT, email TEXT);
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, amount REAL, status TEXT);
INSERT INTO customers VALUES
 (1,'Asha','asha@example.com'), (2,'Ravi','ravi@example.com'),
 (3,'Meera',NULL), (4,'Ravi K','RAVI@example.com'), (5,'','dev@example.com');
INSERT INTO orders VALUES
 (101,1,250.0,'paid'), (102,2,-40.0,'paid'), (103,9,99.0,'pending'),
 (104,1,NULL,'paid'), (105,3,120.0,'shiped');
