CREATE DATABASE epdms1;
USE epdms1;

drop database epdms1;

CREATE TABLE Products (
    product_id INT IDENTITY(1,1) PRIMARY KEY,
    name VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10,2),
    stock INT,
    description TEXT
);

CREATE TABLE Customers (
    customer_id INT IDENTITY(1,1) PRIMARY KEY,
    name VARCHAR(100),
    phone VARCHAR(15),
    email VARCHAR(100),
    address TEXT,
    is_returning BIT DEFAULT 0
);

CREATE TABLE Orders (
    order_id INT IDENTITY(1,1) PRIMARY KEY,
    customer_id INT,
    product_id INT,
    quantity INT,
    total_price DECIMAL(10,2),
    payment_mode VARCHAR(10) CHECK (payment_mode IN ('cash', 'online', 'EMI')),
    order_date DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (customer_id) REFERENCES Customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES Products(product_id)
);

CREATE TABLE Employees (
    employee_id INT IDENTITY(1,1) PRIMARY KEY,
    username VARCHAR(50) UNIQUE,
    password VARCHAR(255),
    role VARCHAR(10) CHECK (role IN ('admin', 'sales'))
);

INSERT INTO Products (name, category, price, stock, description) 
VALUES 
    ('Dell XPS 15', 'Laptop', 120000.00, 10, 'High-performance laptop with Intel i7'),
    ('iPhone 14', 'Smartphone', 80000.00, 15, 'Apple iPhone 14 with 128GB storage'),
    ('Samsung Galaxy S23', 'Smartphone', 75000.00, 12, 'Samsung flagship with Snapdragon 8 Gen 2'),
    ('Logitech Mouse', 'Accessories', 1500.00, 50, 'Wireless mouse with ergonomic design');

INSERT INTO Customers (name, phone, email, address, is_returning) 
VALUES 
    ('John Doe', '9876543210', 'john@example.com', 'New York, USA', 0),
    ('Jane Smith', '8765432109', 'jane@example.com', 'Los Angeles, USA', 1),
    ('Rajesh Kumar', '7894561230', 'rajesh@example.com', 'Delhi, India', 0);

	INSERT INTO Employees (username, password, role) 
VALUES 
    ('admin1', 'admin123', 'admin'),
    ('sales1', 'sales123', 'sales');

INSERT INTO Orders (customer_id, product_id, quantity, total_price, payment_mode)
VALUES (1, 2, 1, 80000.00, 'online');


	
SELECT * FROM Products;
SELECT * FROM Customers;
SELECT * FROM Employees;
SELECT * FROM Orders;

SELECT TABLE_NAME FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_SCHEMA = 'epdms1' AND TABLE_NAME = 'Employees';

SELECT COLUMN_NAME FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME = 'Employees';

SELECT name FROM sys.databases;
SELECT name FROM sys.databases;

SELECT * FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_NAME = 'Employees';

SELECT name, category, price, stock FROM Products;

SELECT COUNT(*) FROM Orders;

ALTER TABLE Orders ALTER COLUMN payment_mode VARCHAR(15);

SELECT name FROM sys.databases;

SELECT * FROM Orders ORDER BY order_date DESC;

SELECT customer_id FROM Customers WHERE name = 'Prathviraj';
INSERT INTO Customers (name, phone, email, address) 
VALUES ('Prathviraj', '9876543210', 'prathviraj@example.com', 'Bangalore');

SELECT customer_id, name FROM Customers;
SELECT customer_id, '[' + name + ']' AS formatted_name FROM Customers;

SELECT * FROM orders ORDER BY order_date DESC;

SELECT * FROM Products ORDER BY product_id DESC;

SELECT COLUMN_NAME, TABLE_NAME 
FROM INFORMATION_SCHEMA.COLUMNS 
WHERE TABLE_NAME IN ('Products', 'Orders');

CREATE TRIGGER UpdateStockAfterOrder
ON Orders
AFTER INSERT
AS
BEGIN
    SET NOCOUNT ON;

    -- Reduce stock based on the new order
    UPDATE Products
    SET stock = stock - i.quantity
    FROM Products p
    INNER JOIN inserted i ON p.product_id = i.product_id;

    -- Optional: Prevent negative stock
    UPDATE Products
    SET stock = 0
    WHERE stock < 0;
END;

INSERT INTO Orders (customer_id, product_id, quantity, total_price, payment_mode, order_date)
VALUES 
    (1, 1, 2, 240000.00, 'Online', GETDATE());


SELECT * FROM Products WHERE product_id = 101;

INSERT INTO Products (name, category, price, stock, description) 
VALUES ('Sample Laptop', 'Electronics', 50000, 10, 'A high-performance laptop');

INSERT INTO Products (name, category, price, stock, description) 
VALUES 
    ('Dell XPS 15', 'Laptop', 120000.00, 10, 'High-performance laptop with Intel i7'),
    ('iPhone 14', 'Smartphone', 80000.00, 15, 'Apple iPhone 14 with 128GB storage'),
    ('Samsung Galaxy S23', 'Smartphone', 75000.00, 12, 'Samsung flagship with Snapdragon 8 Gen 2');
