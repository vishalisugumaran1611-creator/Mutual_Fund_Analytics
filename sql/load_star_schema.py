
import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
DB_PATH = BASE_DIR / "data" / "bluestock_mf.db"
SCHEMA_PATH = BASE_DIR / "sql" / "schema.sql"

conn = sqlite3.connect(DB_PATH)

try:
    conn.execute("PRAGMA foreign_keys = ON")

    with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
        conn.executescript(file.read())

    def load_csv(filename):
        return pd.read_csv(DATA_DIR / f"cleaned_{filename}.csv")

    def clean_date(series):
        return pd.to_datetime(
            series, errors="coerce"
        ).dt.strftime("%Y-%m-%d")

    funds = load_csv("fund_master")
    nav = load_csv("nav_history")
    transactions = load_csv("investor_transactions")
    performance = load_csv("scheme_performance")
    aum = load_csv("aum_by_fund_house")

    for df in [funds, nav, transactions, performance]:
        df["amfi_code"] = pd.to_numeric(
            df["amfi_code"], errors="coerce"
        )

    nav["date"] = clean_date(nav["date"])
    transactions["transaction_date"] = clean_date(
        transactions["transaction_date"]
    )
    aum["date"] = clean_date(aum["date"])

    for table in [
        "fact_nav",
        "fact_transactions",
        "fact_performance",
        "fact_aum",
        "dim_date",
        "dim_fund"
    ]:
        conn.execute(f"DELETE FROM {table}")

    fund_columns = [
        "amfi_code",
        "scheme_name",
        "fund_house",
        "category",
        "sub_category",
        "plan",
        "expense_ratio_pct",
        "risk_category"
    ]

    funds[fund_columns].dropna(
        subset=["amfi_code"]
    ).drop_duplicates(
        subset=["amfi_code"]
    ).to_sql(
        "dim_fund", conn, if_exists="append", index=False
    )

    all_dates = pd.concat([
        nav["date"],
        transactions["transaction_date"],
        aum["date"]
    ], ignore_index=True).dropna().unique()

    date_df = pd.DataFrame({"full_date": all_dates})

    date_df["parsed_date"] = pd.to_datetime(
        date_df["full_date"], errors="coerce"
    )

    date_df = date_df.dropna(subset=["parsed_date"])

    date_df["date_key"] = (
        date_df["parsed_date"].dt.strftime("%Y%m%d").astype(int)
    )

    date_df["day"] = date_df["parsed_date"].dt.day
    date_df["month"] = date_df["parsed_date"].dt.month
    date_df["month_name"] = date_df["parsed_date"].dt.month_name()
    date_df["quarter"] = date_df["parsed_date"].dt.quarter
    date_df["year"] = date_df["parsed_date"].dt.year

    date_df[[
        "date_key",
        "full_date",
        "day",
        "month",
        "month_name",
        "quarter",
        "year"
    ]].drop_duplicates(
        subset=["date_key"]
    ).to_sql(
        "dim_date", conn, if_exists="append", index=False
    )

    fund_map = pd.read_sql(
        "SELECT fund_key, amfi_code FROM dim_fund", conn
    )

    date_map = pd.read_sql(
        "SELECT date_key, full_date FROM dim_date", conn
    )

    nav = nav.merge(
        fund_map, on="amfi_code", how="inner"
    )

    nav = nav.merge(
        date_map, left_on="date", right_on="full_date", how="inner"
    )

    nav[[
        "fund_key", "date_key", "nav"
    ]].to_sql(
        "fact_nav", conn, if_exists="append", index=False
    )

    transactions = transactions.merge(
        fund_map, on="amfi_code", how="inner"
    )

    transactions = transactions.merge(
        date_map,
        left_on="transaction_date",
        right_on="full_date",
        how="inner"
    )

    transactions[[
        "investor_id",
        "fund_key",
        "date_key",
        "transaction_type",
        "amount_inr",
        "state",
        "city",
        "gender",
        "age_group"
    ]].to_sql(
        "fact_transactions", conn, if_exists="append", index=False
    )

    performance = performance.merge(
        fund_map, on="amfi_code", how="inner"
    )

    performance[[
        "fund_key",
        "return_1yr_pct",
        "return_3yr_pct",
        "return_5yr_pct",
        "benchmark_3yr_pct",
        "alpha",
        "beta",
        "sharpe_ratio",
        "sortino_ratio",
        "std_dev_ann_pct",
        "max_drawdown_pct",
        "aum_crore"
    ]].to_sql(
        "fact_performance", conn, if_exists="append", index=False
    )

    aum = aum.merge(
        date_map,
        left_on="date",
        right_on="full_date",
        how="inner"
    )

    aum[[
        "fund_house",
        "date_key",
        "aum_lakh_crore",
        "aum_crore",
        "num_schemes"
    ]].to_sql(
        "fact_aum", conn, if_exists="append", index=False
    )

    conn.commit()

    print("\nSTAR SCHEMA DATA LOADED SUCCESSFULLY!")

    tables = [
        "dim_fund",
        "dim_date",
        "fact_nav",
        "fact_transactions",
        "fact_performance",
        "fact_aum"
    ]

    for table in tables:
        result = pd.read_sql(
            f"SELECT COUNT(*) AS total FROM {table}", conn
        )
        print(f"{table}: {result.iloc[0]['total']} rows")

except Exception as e:
    conn.rollback()
    print("ERROR:", e)

finally:
    conn.close()
