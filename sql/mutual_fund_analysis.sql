CREATE DATABASE bluestock_mutual_fund;
SHOW DATABASES;
USE bluestock_mutual_fund;
SELECT DATABASE();
SHOW TABLES;
SELECT COUNT(*) FROM fund_master;
SELECT * FROM bluestock_mutual_fund.fund_master LIMIT 5;
SELECT COUNT(*) AS total_records
FROM fund_master;