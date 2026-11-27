-- Sales Analysis and Revenue SQL Project
-- SQLite-compatible setup script

DROP TABLE IF EXISTS sales;

CREATE TABLE sales (
    sale_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    product_name TEXT,
    category TEXT,
    city TEXT,
    quantity INTEGER,
    price REAL,
    payment_method TEXT,
    sale_date TEXT
);

INSERT INTO sales VALUES
(101, 'Arun', 'Laptop', 'Electronics', 'Chennai', 2, 55000, 'UPI', '2026-01-05'),
(102, 'Priya', 'Mobile', 'Electronics', 'Madurai', 1, 25000, 'Card', '2026-01-06'),
(103, 'Rahul', 'Shoes', 'Fashion', 'Coimbatore', 3, 3000, 'Cash', '2026-01-07'),
(104, 'Divya', 'Laptop', 'Electronics', 'Chennai', 1, 55000, 'UPI', '2026-01-08'),
(105, 'Karthik', 'Watch', 'Accessories', 'Madurai', 2, 5000, 'Card', '2026-01-09'),
(106, 'Sneha', 'T-Shirt', 'Fashion', 'Trichy', 4, 1200, 'Cash', '2026-01-10'),
(107, 'Vijay', 'Mobile', 'Electronics', 'Chennai', 2, 25000, 'UPI', '2026-01-11'),
(108, 'Anitha', 'Bag', 'Fashion', 'Coimbatore', 2, 2500, 'Card', '2026-01-12'),
(109, 'Manoj', 'Laptop', 'Electronics', 'Madurai', 1, 55000, 'UPI', '2026-01-13'),
(110, 'Keerthana', 'Watch', 'Accessories', 'Chennai', 3, 5000, 'Cash', '2026-01-14'),
(111, 'Suresh', 'Shoes', 'Fashion', 'Trichy', 2, 3000, 'Card', '2026-01-15'),
(112, 'Meena', 'Mobile', 'Electronics', 'Coimbatore', 1, 25000, 'UPI', '2026-01-16'),
(113, 'Ajay', 'Bag', 'Fashion', 'Chennai', 3, 2500, 'Cash', '2026-01-17'),
(114, 'Pavithra', 'T-Shirt', 'Fashion', 'Madurai', 5, 1200, 'Card', '2026-01-18'),
(115, 'Gokul', 'Laptop', 'Electronics', 'Trichy', 2, 55000, 'UPI', '2026-01-19'),
(116, 'Nisha', 'Watch', 'Accessories', 'Coimbatore', 1, 5000, 'Cash', '2026-01-20'),
(117, 'Bala', 'Mobile', 'Electronics', 'Chennai', 1, 25000, 'Card', '2026-01-21'),
(118, 'Ramya', 'Shoes', 'Fashion', 'Madurai', 2, 3000, 'UPI', '2026-01-22'),
(119, 'Surya', 'Bag', 'Fashion', 'Trichy', 1, 2500, 'Cash', '2026-01-23'),
(120, 'Harini', 'Laptop', 'Electronics', 'Coimbatore', 1, 55000, 'Card', '2026-01-24');
