Project Description:

This project helps a business analyse its sales performance. It stores customer orders, product details, sales amounts, quantities, and payment information.

Using SQL Aggregate Functions, we can calculate total revenue, average sales, highest sales, lowest sales, and the number of orders. We can also group sales by category, city, and payment method.

1: Create Database

CREATE DATABASE sales_management;

USE sales_management;

2: Create Sales Table

CREATE TABLE sales (
    sale_id INT PRIMARY KEY,
    customer_name VARCHAR(100),
    product_name VARCHAR(100),
    category VARCHAR(50),
    city VARCHAR(50),
    quantity INT,
    price DECIMAL(10,2),
    payment_method VARCHAR(50),
    sale_date DATE
);

3: Insert Sample Data
Let's insert 20 sample sales records.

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

Important: For our analysis, the total sale amount is:

quantity * price

4: COUNT()
COUNT() is used to count the number of records.

1. Count total sales.

SELECT COUNT(*) AS total_sales
FROM sales;

Expected output: 20

2. Count customers from Chennai.

SELECT COUNT(*) AS chennai_sales
FROM sales
WHERE city = 'Chennai';

3. Count unique customers.

SELECT COUNT(DISTINCT customer_name) AS unique_customers
FROM sales;

5: SUM()
SUM() calculates the total value of a column.

1. Calculate total quantity sold.

SELECT SUM(quantity) AS total_quantity
FROM sales;

2. Calculate total revenue.

SELECT SUM(quantity * price) AS total_revenue
FROM sales;

3. Calculate total revenue from Electronics.

SELECT SUM(quantity * price) AS electronics_revenue
FROM sales
WHERE category = 'Electronics';

6: AVG()
AVG() calculates the average value.

1. Find average product price.

SELECT AVG(price) AS average_price
FROM sales;

2. Find average quantity sold.

SELECT AVG(quantity) AS average_quantity
FROM sales;

3. Find average sales revenue per order.

SELECT AVG(quantity * price) AS average_order_value
FROM sales;

7: MIN()
MIN() finds the smallest value.

1. Find the lowest product price.

SELECT MIN(price) AS lowest_price
FROM sales;

2. Find the lowest quantity sold.

SELECT MIN(quantity) AS lowest_quantity
FROM sales;

3. Find the lowest order value.

SELECT MIN(quantity * price) AS lowest_order_value
FROM sales;

8: MAX()
MAX() finds the largest value.

1. Find the highest product price.

SELECT MAX(price) AS highest_price
FROM sales;

2. Find the highest quantity sold.

SELECT MAX(quantity) AS highest_quantity
FROM sales;

3. Find the highest order value.

SELECT MAX(quantity * price) AS highest_order_value
FROM sales;

9: GROUP BY
GROUP BY groups records that have the same values.

1. Total sales by category.

SELECT
    category,
    SUM(quantity * price) AS total_revenue
FROM sales
GROUP BY category;

2. Count sales by city.

SELECT
    city,
    COUNT(*) AS total_orders
FROM sales
GROUP BY city;

3. Total quantity sold by product.

SELECT
    product_name,
    SUM(quantity) AS total_quantity
FROM sales
GROUP BY product_name;

10: HAVING
HAVING filters grouped results.

1. Find categories with revenue greater than ₹1,00,000.

SELECT
    category,
    SUM(quantity * price) AS total_revenue
FROM sales
GROUP BY category
HAVING total_revenue > 100000;

2. Find cities having more than 3 orders.

SELECT
    city,
    COUNT(*) AS total_orders
FROM sales
GROUP BY city
HAVING COUNT(*) > 3;

3. Find products with total quantity sold greater than 3.

SELECT
    product_name,
    SUM(quantity) AS total_quantity
FROM sales
GROUP BY product_name
HAVING SUM(quantity) > 3;

11: WHERE vs HAVING

WHERE	                                        HAVING
Filters individual rows.	                Filters grouped results.
Used before GROUP BY.	                      	Used after GROUP BY.
Generally used with normal columns.		Commonly used with aggregate functions.
Cannot directly filter aggregate results.	Can filter aggregate results.


WHERE Example
Find Electronics sales records.

SELECT *
FROM sales
WHERE category = 'Electronics';

HAVING Example
Find categories with more than 5 orders.

SELECT
    category,
    COUNT(*) AS total_orders
FROM sales
GROUP BY category
HAVING COUNT(*) > 5;

Combining WHERE and HAVING
Find Electronics sales from Chennai and display the category only if total revenue exceeds ₹50,000.

SELECT
    category,
    SUM(quantity * price) AS total_revenue
FROM sales
WHERE city = 'Chennai'
AND category = 'Electronics'
GROUP BY category
HAVING SUM(quantity * price) > 50000;

12: GROUP BY Multiple Columns
We can group data using more than one column.

1. Group sales by city and category.

SELECT
    city,
    category,
    SUM(quantity * price) AS total_revenue
FROM sales
GROUP BY city, category;

2. Group sales by payment method and city.

SELECT
    payment_method,
    city,
    COUNT(*) AS total_orders
FROM sales
GROUP BY payment_method, city;

3. Group sales by product and payment method.

SELECT
    product_name,
    payment_method,
    SUM(quantity) AS total_quantity
FROM sales
GROUP BY product_name, payment_method;

13: Aggregate Functions with Conditions
Now let's combine multiple aggregate functions with WHERE and GROUP BY.

1. Calculate total, average, maximum, and minimum revenue by category.

SELECT
    category,
    COUNT(*) AS total_orders,
    SUM(quantity * price) AS total_revenue,
    AVG(quantity * price) AS average_revenue,
    MAX(quantity * price) AS highest_revenue,
    MIN(quantity * price) AS lowest_revenue
FROM sales
GROUP BY category;

2. Find total revenue from Chennai.

SELECT
    SUM(quantity * price) AS chennai_revenue
FROM sales
WHERE city = 'Chennai';

3. Find average sales from Electronics products.

SELECT
    AVG(quantity * price) AS average_electronics_sales
FROM sales
WHERE category = 'Electronics';

4. Find cities where total revenue exceeds ₹1,00,000.

SELECT
    city,
    SUM(quantity * price) AS total_revenue
FROM sales
GROUP BY city
HAVING SUM(quantity * price) > 100000;























