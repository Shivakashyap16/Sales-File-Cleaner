
import sqlite3
import csv
import os


# -----------------------------------------
# MAIN FUNCTION
# -----------------------------------------

def main():

    connection = None

    try:

        # STEP 1: CONNECT TO DATABASE

        connection = sqlite3.connect("sales.db")
        cursor = connection.cursor()

        print("Connected to SQLite database!")


        # STEP 2: CREATE SALES TABLE

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            order_id INTEGER,
            date TEXT,
            product TEXT,
            price REAL,
            quantity INTEGER,
            total_sales REAL
        )
        """)

        print("Sales table created successfully!")


        # STEP 3: READ CLEAN CSV FILE

        csv_file = "output/sales_clean.csv"

        if not os.path.exists(csv_file):
            raise FileNotFoundError(
                "sales_clean.csv not found. Run main.py first."
            )

        with open(csv_file, "r", newline="") as file:

            reader = csv.DictReader(file)
            sales_data = list(reader)

        if not sales_data:
            raise ValueError("No sales records found in CSV file.")


        # STEP 4: INSERT DATA INTO DATABASE

        cursor.execute("DELETE FROM sales")

        for row in sales_data:

            cursor.execute("""
            INSERT INTO sales (
                order_id,
                date,
                product,
                price,
                quantity,
                total_sales
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """, (
                int(row["order_id"]),
                row["date"],
                row["product"],
                float(row["price"]),
                int(row["quantity"]),
                float(row["total_sales"])
            ))

        connection.commit()

        print("\nSales data inserted successfully!")
        print("Total records inserted:", len(sales_data))


        # STEP 5: PRODUCT-WISE REVENUE

        print("\nTOP PRODUCTS BY REVENUE")

        cursor.execute("""
        SELECT product, SUM(total_sales) AS revenue
        FROM sales
        GROUP BY product
        ORDER BY revenue DESC
        """)

        product_results = cursor.fetchall()

        for row in product_results:
            print(row[0], ":", round(row[1], 2))


        # STEP 6: SALES SUMMARY

        cursor.execute("""
        SELECT SUM(total_sales)
        FROM sales
        """)

        total_revenue = cursor.fetchone()[0]

        cursor.execute("""
        SELECT product, SUM(quantity) AS total_quantity
        FROM sales
        GROUP BY product
        ORDER BY total_quantity DESC
        LIMIT 1
        """)

        best_product = cursor.fetchone()

        print("\nSALES SUMMARY")
        print("Total Revenue:", round(total_revenue, 2))

        if best_product:
            print(
                "Best-Selling Product:",
                best_product[0],
                f"({best_product[1]} units)"
            )


        # STEP 7: DAILY REVENUE

        print("\nDAILY REVENUE")

        cursor.execute("""
        SELECT date, SUM(total_sales) AS daily_revenue
        FROM sales
        GROUP BY date
        ORDER BY date
        """)

        daily_results = cursor.fetchall()

        for row in daily_results:
            print(row[0], ":", round(row[1], 2))


        print("\nDatabase operation completed!")


    except Exception as error:

        print("\nDatabase operation failed!")
        print("Error:", error)

        if connection is not None:
            connection.rollback()


    finally:

        # STEP 8: CLOSE DATABASE CONNECTION

        if connection is not None:
            connection.close()
            print("\nDatabase connection closed!")


# EXECUTE MAIN FUNCTION

if __name__ == "__main__":
    main()
