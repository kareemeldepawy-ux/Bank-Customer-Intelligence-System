CREATE DATABASE IF NOT EXISTS bank_customer_intelligence CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE bank_customer_intelligence;

CREATE TABLE IF NOT EXISTS customers (
 customer_id INT PRIMARY KEY,
 full_name VARCHAR(120) NOT NULL,
 age INT,
 city VARCHAR(80),
 segment VARCHAR(40),
 join_date DATE,
 monthly_income DECIMAL(12,2),
 created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS accounts (
 account_id INT PRIMARY KEY,
 customer_id INT NOT NULL,
 account_type VARCHAR(40),
 balance DECIMAL(14,2) DEFAULT 0,
 status VARCHAR(20) DEFAULT 'active',
 CONSTRAINT fk_accounts_customer FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS transactions (
 transaction_id INT PRIMARY KEY,
 customer_id INT NOT NULL,
 transaction_date DATE NOT NULL,
 transaction_type VARCHAR(30),
 amount DECIMAL(14,2) NOT NULL,
 channel VARCHAR(30),
 CONSTRAINT fk_transactions_customer FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
) ENGINE=InnoDB;

CREATE INDEX idx_transactions_customer_date ON transactions(customer_id, transaction_date);
CREATE INDEX idx_customers_city ON customers(city);
