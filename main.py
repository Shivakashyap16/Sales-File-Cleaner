
import csv
import os
import math
from collections import defaultdict
from datetime import datetime


# -----------------------------------------
# STEP 1: BRONZE - READ RAW DATA
# -----------------------------------------

def read_raw_data():

    with open("sales_raw.csv", "r", newline="") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    print("BRONZE STAGE")
    print("Raw records loaded:", len(data))

    return data


# -----------------------------------------
# STEP 2: SILVER - CLEAN THE DATA
# -----------------------------------------

def clean_data(raw_data):

    clean_rows = []
    rejected_rows = []

    # Store order IDs to identify duplicates
    seen_order_ids = set()

    for row in raw_data:

        reasons = []

        # Remove unnecessary spaces
        order_id = (row.get("order_id") or "").strip()
        date = (row.get("date") or "").strip()
        product = (row.get("product") or "").strip().lower()
        price = (row.get("price") or "").strip()
        quantity = (row.get("quantity") or "").strip()

        # -----------------------------------------
        # VALIDATE ORDER ID
        # -----------------------------------------

        if not order_id:

            reasons.append("Missing order ID")

        else:

            try:
                numeric_order_id = int(order_id)

                if numeric_order_id <= 0:
                    reasons.append("Invalid order ID")

                elif numeric_order_id in seen_order_ids:
                    reasons.append("Duplicate order ID")

                else:
                    seen_order_ids.add(numeric_order_id)

            except ValueError:
                reasons.append("Invalid order ID")

        # -----------------------------------------
        # VALIDATE DATE AND PRODUCT
        # -----------------------------------------

        if not date:
            reasons.append("Missing date")

        else:

            try:
                datetime.strptime(date, "%Y-%m-%d")

            except ValueError:
                reasons.append("Invalid date")

        if not product:
            reasons.append("Missing product")

        # -----------------------------------------
        # VALIDATE PRICE
        # -----------------------------------------

        try:

            price = float(price)

            if not math.isfinite(price):
                reasons.append("Invalid or non-finite price")

            elif price < 0:
                reasons.append("Negative price")

        except ValueError:
            reasons.append("Invalid or missing price")
            price = None

        # -----------------------------------------
        # VALIDATE QUANTITY
        # -----------------------------------------

        try:

            quantity = int(quantity)

            if quantity <= 0:
                reasons.append("Invalid quantity")

        except ValueError:
            reasons.append("Invalid or missing quantity")
            quantity = None

        # -----------------------------------------
        # SEPARATE VALID AND INVALID RECORDS
        # -----------------------------------------

        if reasons:

            rejected_row = row.copy()
            rejected_row["reason"] = "; ".join(reasons)

            rejected_rows.append(rejected_row)

        else:

            clean_row = {
                "order_id": order_id,
                "date": date,
                "product": product,
                "price": price,
                "quantity": quantity,
                "total_sales": round(price * quantity, 2)
            }

            clean_rows.append(clean_row)

    print("\nSILVER STAGE")
    print("Good rows:", len(clean_rows))
    print("Rejected rows:", len(rejected_rows))

    return clean_rows, rejected_rows


# -----------------------------------------
# STEP 3: SAVE CLEANED AND REJECTED DATA
# -----------------------------------------

def save_csv(filename, rows, columns):

    with open(filename, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=columns
        )

        writer.writeheader()
        writer.writerows(rows)


def save_clean_data(clean_rows):

    save_csv(
        "output/sales_clean.csv",
        clean_rows,
        [
            "order_id",
            "date",
            "product",
            "price",
            "quantity",
            "total_sales"
        ]
    )


def save_rejected_data(rejected_rows):

    # Include original CSV columns and rejection reason
    columns = [
        "order_id",
        "date",
        "product",
        "price",
        "quantity",
        "reason"
    ]

    save_csv(
        "output/sales_rejected.csv",
        rejected_rows,
        columns
    )


# -----------------------------------------
# STEP 4: GOLD - GENERATE SALES REPORT
# -----------------------------------------

def generate_report(clean_rows):

    product_sales = defaultdict(float)
    daily_sales = defaultdict(float)

    for row in clean_rows:

        product = row["product"]
        date = row["date"]
        sales = row["total_sales"]

        product_sales[product] += sales
        daily_sales[date] += sales

    # Sort products by highest sales
    sorted_products = sorted(
        product_sales.items(),
        key=lambda x: x[1],
        reverse=True
    )

    # Calculate average daily sales
    average_sales = (
        sum(daily_sales.values()) / len(daily_sales)
        if daily_sales else 0
    )

    # Calculate sales spike threshold
    spike_threshold = 1.5 * average_sales

    report_rows = []

    print("\nGOLD STAGE")
    print("\nTOP PRODUCTS BY SALES")

    for product, sales in sorted_products:

        print(product, ":", round(sales, 2))

        report_rows.append({
            "report_type": "Product",
            "item": product,
            "total_sales": round(sales, 2),
            "alert": ""
        })

    print("\nDAILY SALES")

    for date, sales in sorted(daily_sales.items()):

        alert = ""

        if sales > spike_threshold:
            alert = "HIGH SALES SPIKE"

        print(date, ":", round(sales, 2), alert)

        report_rows.append({
            "report_type": "Daily",
            "item": date,
            "total_sales": round(sales, 2),
            "alert": alert
        })

    return report_rows


# -----------------------------------------
# STEP 5: MAIN FUNCTION
# -----------------------------------------

def main():

    try:

        # Create output folder
        os.makedirs("output", exist_ok=True)

        # Bronze Stage
        raw_data = read_raw_data()

        # Silver Stage
        clean_rows, rejected_rows = clean_data(raw_data)

        save_clean_data(clean_rows)
        save_rejected_data(rejected_rows)

        # Gold Stage
        report_rows = generate_report(clean_rows)

        save_csv(
            "output/sales_report.csv",
            report_rows,
            [
                "report_type",
                "item",
                "total_sales",
                "alert"
            ]
        )

        print("\nSALES DATA PROCESSING COMPLETED!")
        print("--------------------------------")
        print("Files saved successfully:")
        print("1. sales_clean.csv")
        print("2. sales_rejected.csv")
        print("3. sales_report.csv")

    except FileNotFoundError as error:

        print("\nFile Error:", error)

    except PermissionError as error:

        print("\nPermission Error:", error)
        print("Please close any files that may be using the output CSV files.")

    except Exception as error:

        print("\nAn unexpected error occurred:", error)


# -----------------------------------------
# STEP 6: RUN THE PROGRAM
# -----------------------------------------

if __name__ == "__main__":
    main()
