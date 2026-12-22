import pandas as pd
import sqlite3
import os

project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

processed_folder = os.path.join(project_folder, "data", "processed")
schema_file = os.path.join(os.path.dirname(__file__), "schema.sql")
database_file = os.path.join(project_folder, "data", "bluestock_mf.db")

datasets = {
    "cleaned_fund_master.csv": "fund_master",
    "cleaned_nav_history.csv": "nav_history",
    "cleaned_aum_by_fund_house.csv": "aum_by_fund_house",
    "cleaned_monthly_sip_inflows.csv": "monthly_sip_inflows",
    "cleaned_category_inflows.csv": "category_inflows",
    "cleaned_industry_folio_count.csv": "industry_folio_count",
    "cleaned_scheme_performance.csv": "scheme_performance",
    "cleaned_investor_transactions.csv": "investor_transactions",
    "cleaned_portfolio_holdings.csv": "portfolio_holdings",
    "cleaned_benchmark_indices.csv": "benchmark_indices"
}

conn = sqlite3.connect(database_file)

with open(schema_file, "r") as file:
    conn.executescript(file.read())

for filename, table_name in datasets.items():

    file_path = os.path.join(processed_folder, filename)

    if os.path.exists(file_path):

        df = pd.read_csv(file_path)

        conn.execute(f'DELETE FROM "{table_name}"')

        df.to_sql(table_name, conn, if_exists="append", index=False)

        count = conn.execute(
            f'SELECT COUNT(*) FROM "{table_name}"'
        ).fetchone()[0]

        print(table_name, "loaded successfully:", count, "records")

    else:
        print("File not found:", filename)

conn.commit()
conn.close()

print("\nDATABASE CREATED SUCCESSFULLY!")