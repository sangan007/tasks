CREATE SCHEMA IF NOT EXISTS retail_db;
CREATE TABLE IF NOT EXISTS retail_db.sales_blue (txn_id STRING, customer_id STRING, amount DOUBLE, app_version STRING);
CREATE TABLE IF NOT EXISTS retail_db.sales_green (txn_id STRING, customer_id STRING, amount DOUBLE, app_version STRING);
