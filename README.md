# Daily-Sales-File-Cleaner 📊

Welcome to the *Daily Sales File Cleaner* project! This is a Python-based data processing project designed to clean, validate, and analyse daily sales data stored in CSV files. It follows the **Bronze, Silver, and Gold architecture** to process raw sales records, separate invalid data, generate sales reports, and store cleaned data in an SQLite database.

The project also performs product-wise and daily revenue analysis and identifies unusual sales spikes.

# 🛠️ Setup Instructions

Follow these steps to get the project running on your local machine:

### Prerequisites

- Python 3.x installed on your system.
- Visual Studio Code or any Python-compatible IDE.
- SQLite database support (included with Python).

*No external Python libraries are required.*

### Steps

1. Clone or download this repository to your local machine.

2. Navigate to the project directory:

   ```bash
   cd SalesFilesCleaner
   ```

3. Run the main Python file to process the raw sales data:

   ```bash
   python main.py
   ```

4. Run the database file to store the cleaned sales records in SQLite:

   ```bash
   python database.py
   ```

5. The processed CSV files and SQLite database will be available in the project directory.

# ⚙️ Project Architecture

The project follows the **Bronze, Silver, and Gold architecture**:

- **Bronze Layer:** Reads the original sales data from `sales_raw.csv` without modifying it.
- **Silver Layer:** Cleans and validates the data by removing unnecessary spaces, standardising product names, checking order IDs, and validating dates, prices, and quantities. Invalid records are stored separately.
- **Gold Layer:** Generates product-wise and daily sales reports, calculates average daily sales, and identifies high sales spikes.

# 📁 Project Structure

```text
SalesFilesCleaner/
│
├── sales_raw.csv
├── main.py
├── database.py
├── queries.sql
├── sales.db
│
└── output/
    ├── sales_clean.csv
    ├── sales_rejected.csv
    └── sales_report.csv
```

# 📈 Features

- CSV data ingestion and processing.
- Data cleaning and standardisation.
- Order ID, date, price, and quantity validation.
- Duplicate order ID detection.
- Separation of valid and rejected records.
- Product-wise revenue analysis.
- Daily sales aggregation.
- High sales spike detection.
- SQLite database integration.
- SQL queries for sales analysis.

# 🗄️ Database & SQL Analysis

The project uses **SQLite** to store the cleaned sales records.

The `queries.sql` file contains SQL queries to perform:

- Daily revenue analysis.
- Total revenue calculation.
- Best-selling product identification.
- Product-wise quantity analysis.
- Product-wise revenue analysis.
- Average order value calculation.

# 📊 Sample Results

After processing the sample dataset:

- Total raw records: 15
- Clean records: 13
- Rejected records: 2
- Total revenue: 4900.0
- Best-selling product by quantity: Mouse (5 units)
- High sales spike detected on: 2026-12-03

# 🔧 Customization

- Add or modify sales records in `sales_raw.csv` to test different datasets.
- Modify `main.py` to add new data validation rules or sales analysis features.
- Update `database.py` to perform additional database operations.
- Add new SQL queries in `queries.sql` for further analysis.

---

**Technologies Used:** Python | CSV | SQLite | SQL