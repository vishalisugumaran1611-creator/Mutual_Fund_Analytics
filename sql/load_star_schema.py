
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, event

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
DB_PATH = BASE_DIR / "data" / "bluestock_mf.db"
SCHEMA_PATH = BASE_DIR / "sql" / "schema.sql"

engine = create_engine(f"sqlite:///{DB_PATH}")

@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


def load_csv(filename):
    return pd.read_csv(DATA_DIR / f"cleaned_{filename}.csv")


def clean_date(series):
    return pd.to_datetime(
        series, errors="coerce"
    ).dt.strftime("%Y-%m-%d")


try:
    print("Loading cleaned CSV files...")

    datasets = {
        "fund_master": load_csv("fund_master"),
        "nav_history": load_csv("nav_history"),
        "aum_by_fund_house": load_csv("aum_by_fund_house"),
        "monthly_sip_inflows": load_csv("monthly_sip_inflows"),
        "category_inflows": load_csv("category_inflows"),
        "industry_folio_count": load_csv("industry_folio_count"),
        "scheme_performance": load_csv("scheme_performance"),
        "investor_transactions": load_csv("investor_transactions"),
        "portfolio_holdings": load_csv("portfolio_holdings"),
        "benchmark_indices": load_csv("benchmark_indices")
    }

    funds = datasets["fund_master"].copy()
    nav = datasets["nav_history"].copy()
    transactions = datasets["investor_transactions"].copy()
    performance = datasets["scheme_performance"].copy()
    aum = datasets["aum_by_fund_house"].copy()

    # Standardize AMFI codes
    for df in [funds, nav, transactions, performance]:
        df["amfi_code"] = pd.to_numeric(
            df["amfi_code"], errors="coerce"
        )

    funds = funds.dropna(subset=["amfi_code"]).copy()
    funds["amfi_code"] = funds["amfi_code"].astype(int)

    for df in [nav, transactions, performance]:
        df = df.dropna(subset=["amfi_code"]).copy()
        df["amfi_code"] = df["amfi_code"].astype(int)

        if "nav" in df.columns:
            nav = df
        elif "transaction_type" in df.columns:
            transactions = df
        elif "return_1yr_pct" in df.columns:
            performance = df

    # Clean dates
    nav["date"] = clean_date(nav["date"])
    transactions["transaction_date"] = clean_date(
        transactions["transaction_date"]
    )
    aum["date"] = clean_date(aum["date"])

    datasets["portfolio_holdings"]["portfolio_date"] = clean_date(
        datasets["portfolio_holdings"]["portfolio_date"]
    )

    datasets["benchmark_indices"]["date"] = clean_date(
        datasets["benchmark_indices"]["date"]
    )

    # Update cleaned copies
    datasets["fund_master"] = funds
    datasets["nav_history"] = nav
    datasets["investor_transactions"] = transactions
    datasets["scheme_performance"] = performance
    datasets["aum_by_fund_house"] = aum

    # Create all tables from schema.sql
    print("Creating database tables...")

    with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
        schema = file.read()

    raw_connection = engine.raw_connection()

    try:
        raw_connection.executescript(schema)
        raw_connection.commit()
    finally:
        raw_connection.close()

    # Load data using one transaction
    with engine.begin() as conn:

        delete_order = [
            "fact_nav",
            "fact_transactions",
            "fact_performance",
            "fact_aum",
            "dim_date",
            "dim_fund",
            "fund_master",
            "nav_history",
            "aum_by_fund_house",
            "monthly_sip_inflows",
            "category_inflows",
            "industry_folio_count",
            "scheme_performance",
            "investor_transactions",
            "portfolio_holdings",
            "benchmark_indices"
        ]

        print("Clearing previous records...")

        for table in delete_order:
            conn.exec_driver_sql(f"DELETE FROM {table}")

        # Load all 10 cleaned datasets
        print("Loading all 10 cleaned datasets...")

        for table, df in datasets.items():
            df.to_sql(
                table,
                conn,
                if_exists="append",
                index=False
            )

        # DIM FUND
        print("Loading dim_fund...")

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

        funds[fund_columns].drop_duplicates(
            subset=["amfi_code"]
        ).to_sql(
            "dim_fund",
            conn,
            if_exists="append",
            index=False
        )

        # DIM DATE
        print("Loading dim_date...")

        all_dates = pd.concat(
            [
                nav["date"],
                transactions["transaction_date"],
                aum["date"]
            ],
            ignore_index=True
        ).dropna().unique()

        date_df = pd.DataFrame({
            "full_date": all_dates
        })

        date_df["parsed_date"] = pd.to_datetime(
            date_df["full_date"], errors="coerce"
        )

        date_df = date_df.dropna(
            subset=["parsed_date"]
        ).copy()

        date_df["date_key"] = (
            date_df["parsed_date"]
            .dt.strftime("%Y%m%d")
            .astype(int)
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
            "dim_date",
            conn,
            if_exists="append",
            index=False
        )

        # Create lookup tables
        fund_map = pd.read_sql_query(
            "SELECT fund_key, amfi_code FROM dim_fund",
            conn
        )

        date_map = pd.read_sql_query(
            "SELECT date_key, full_date FROM dim_date",
            conn
        )

        # FACT NAV
        print("Loading fact_nav...")

        nav_fact = nav.merge(
            fund_map,
            on="amfi_code",
            how="inner"
        )

        nav_fact = nav_fact.merge(
            date_map,
            left_on="date",
            right_on="full_date",
            how="inner"
        )

        nav_fact[[
            "fund_key",
            "date_key",
            "nav"
        ]].to_sql(
            "fact_nav",
            conn,
            if_exists="append",
            index=False
        )

        # FACT TRANSACTIONS
        print("Loading fact_transactions...")

        transaction_fact = transactions.merge(
            fund_map,
            on="amfi_code",
            how="inner"
        )

        transaction_fact = transaction_fact.merge(
            date_map,
            left_on="transaction_date",
            right_on="full_date",
            how="inner"
        )

        transaction_fact[[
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
            "fact_transactions",
            conn,
            if_exists="append",
            index=False
        )

        # FACT PERFORMANCE
        print("Loading fact_performance...")

        performance_fact = performance.merge(
            fund_map,
            on="amfi_code",
            how="inner"
        )

        performance_fact[[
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
            "fact_performance",
            conn,
            if_exists="append",
            index=False
        )

        # FACT AUM
        print("Loading fact_aum...")

        aum_fact = aum.merge(
            date_map,
            left_on="date",
            right_on="full_date",
            how="inner"
        )

        aum_fact[[
            "fund_house",
            "date_key",
            "aum_lakh_crore",
            "aum_crore",
            "num_schemes"
        ]].to_sql(
            "fact_aum",
            conn,
            if_exists="append",
            index=False
        )

    # VERIFY ROW COUNTS
    print("\nALL 10 CLEANED DATASETS LOADED!")

    print("\nDATASET ROW COUNTS:")

    with engine.connect() as conn:

        for table in datasets:
            count = pd.read_sql_query(
                f"SELECT COUNT(*) AS total FROM {table}",
                conn
            ).iloc[0]["total"]

            print(f"{table}: {count} rows")

        print("\nSTAR SCHEMA ROW COUNTS:")

        star_tables = [
            "dim_fund",
            "dim_date",
            "fact_nav",
            "fact_transactions",
            "fact_performance",
            "fact_aum"
        ]

        for table in star_tables:
            count = pd.read_sql_query(
                f"SELECT COUNT(*) AS total FROM {table}",
                conn
            ).iloc[0]["total"]

            print(f"{table}: {count} rows")

        # Foreign key verification
        print("\nFOREIGN KEY CHECK:")

        for table in [
            "fact_nav",
            "fact_transactions",
            "fact_performance",
            "fact_aum"
        ]:
            result = conn.exec_driver_sql(
                f"PRAGMA foreign_key_check({table})"
            ).fetchall()

            print(f"{table}: {'PASS' if not result else 'FAILED'}")

    print("\nDATABASE LOADING COMPLETED SUCCESSFULLY!")

except Exception as e:
    print("\nERROR:", e)

finally:
    engine.dispose()
