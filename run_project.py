from pathlib import Path
import sqlite3

project_dir = Path(__file__).resolve().parent
database_path = project_dir / "sales_management.db"

connection = sqlite3.connect(database_path)
connection.row_factory = sqlite3.Row
setup_sql = (project_dir / "sales_management.sql").read_text(encoding="utf-8")
connection.executescript(setup_sql)

def run(title, sql):
    print(f"\n{title}")
    print("-" * 100)
    rows = connection.execute(sql).fetchall()
    if rows:
        print(" | ".join(rows[0].keys()))
        for row in rows:
            print(" | ".join("NULL" if value is None else str(value) for value in row))
    print(f"Rows: {len(rows)}")

run("COUNT - Total Sales", "SELECT COUNT(*) AS total_sales FROM sales")
run("COUNT - Chennai Sales", "SELECT COUNT(*) AS chennai_sales FROM sales WHERE city = 'Chennai'")
run("COUNT - Unique Customers", "SELECT COUNT(DISTINCT customer_name) AS unique_customers FROM sales")
run("SUM - Total Quantity", "SELECT SUM(quantity) AS total_quantity FROM sales")
run("SUM - Total Revenue", "SELECT SUM(quantity * price) AS total_revenue FROM sales")
run("SUM - Electronics Revenue", "SELECT SUM(quantity * price) AS electronics_revenue FROM sales WHERE category = 'Electronics'")
run("AVG - Average Product Price", "SELECT AVG(price) AS average_price FROM sales")
run("AVG - Average Quantity", "SELECT AVG(quantity) AS average_quantity FROM sales")
run("AVG - Average Order Value", "SELECT AVG(quantity * price) AS average_order_value FROM sales")
run("MIN and MAX - Price and Quantity", "SELECT MIN(price) AS lowest_price, MAX(price) AS highest_price, MIN(quantity) AS lowest_quantity, MAX(quantity) AS highest_quantity FROM sales")
run("MIN and MAX - Order Values", "SELECT MIN(quantity * price) AS lowest_order_value, MAX(quantity * price) AS highest_order_value FROM sales")
run("GROUP BY - Revenue by Category", "SELECT category, SUM(quantity * price) AS total_revenue FROM sales GROUP BY category")
run("GROUP BY - Orders by City", "SELECT city, COUNT(*) AS total_orders FROM sales GROUP BY city")
run("GROUP BY - Quantity by Product", "SELECT product_name, SUM(quantity) AS total_quantity FROM sales GROUP BY product_name")
run("HAVING - Categories Above 100000", "SELECT category, SUM(quantity * price) AS total_revenue FROM sales GROUP BY category HAVING SUM(quantity * price) > 100000")
run("HAVING - Cities Above 3 Orders", "SELECT city, COUNT(*) AS total_orders FROM sales GROUP BY city HAVING COUNT(*) > 3")
run("HAVING - Products Above 3 Units", "SELECT product_name, SUM(quantity) AS total_quantity FROM sales GROUP BY product_name HAVING SUM(quantity) > 3")
run("WHERE vs HAVING - Categories Above 5 Orders", "SELECT category, COUNT(*) AS total_orders FROM sales GROUP BY category HAVING COUNT(*) > 5")
run("WHERE and HAVING - Chennai Electronics Above 50000", "SELECT category, SUM(quantity * price) AS total_revenue FROM sales WHERE city = 'Chennai' AND category = 'Electronics' GROUP BY category HAVING SUM(quantity * price) > 50000")
run("GROUP BY - City and Category", "SELECT city, category, SUM(quantity * price) AS total_revenue FROM sales GROUP BY city, category")
run("GROUP BY - Payment Method and City", "SELECT payment_method, city, COUNT(*) AS total_orders FROM sales GROUP BY payment_method, city")
run("GROUP BY - Product and Payment Method", "SELECT product_name, payment_method, SUM(quantity) AS total_quantity FROM sales GROUP BY product_name, payment_method")
run("Category Aggregate Summary", "SELECT category, COUNT(*) AS total_orders, SUM(quantity * price) AS total_revenue, AVG(quantity * price) AS average_revenue, MAX(quantity * price) AS highest_revenue, MIN(quantity * price) AS lowest_revenue FROM sales GROUP BY category")
run("Chennai Revenue", "SELECT SUM(quantity * price) AS chennai_revenue FROM sales WHERE city = 'Chennai'")
run("Average Electronics Sale", "SELECT AVG(quantity * price) AS average_electronics_sales FROM sales WHERE category = 'Electronics'")
run("Cities Above 100000 Revenue", "SELECT city, SUM(quantity * price) AS total_revenue FROM sales GROUP BY city HAVING SUM(quantity * price) > 100000")

print("\nDatabase:", database_path)
connection.close()
