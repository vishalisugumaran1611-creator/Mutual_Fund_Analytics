
import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "processed"

nav = pd.read_csv(DATA_DIR / "cleaned_nav_history.csv")
funds = pd.read_csv(DATA_DIR / "cleaned_fund_master.csv")

nav["date"] = pd.to_datetime(nav["date"], errors="coerce")
nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")

nav = nav.dropna(subset=["amfi_code", "date", "nav"])
nav = nav.sort_values(["amfi_code", "date"])

nav["daily_return"] = (
    nav.groupby("amfi_code")["nav"].pct_change(fill_method=None)
)

sharpe_data = nav.groupby("amfi_code")["daily_return"].agg(
    ["mean", "std"]
).reset_index()

sharpe_data["sharpe_ratio"] = (
    sharpe_data["mean"] / sharpe_data["std"]
) * np.sqrt(252)

recommender_data = funds[
    ["amfi_code", "scheme_name", "risk_category"]
].merge(
    sharpe_data[["amfi_code", "sharpe_ratio"]],
    on="amfi_code",
    how="inner"
)

recommender_data = recommender_data.dropna(
    subset=["sharpe_ratio", "risk_category"]
)

def recommend_funds(risk_appetite):

    risk_appetite = risk_appetite.strip().title()

    categories = {
        "Low": ["Low"],
        "Moderate": ["Moderate"],
        "High": ["High", "Moderately High", "Very High"]
    }

    if risk_appetite not in categories:
        print("Invalid risk appetite. Choose Low, Moderate, or High.")
        return

    recommendations = recommender_data[
        recommender_data["risk_category"].isin(
            categories[risk_appetite]
        )
    ].sort_values(
        "sharpe_ratio",
        ascending=False
    ).head(3)

    print(f"\nTop 3 Funds for {risk_appetite} Risk Appetite:")

    print(
        recommendations[
            ["scheme_name", "risk_category", "sharpe_ratio"]
        ].to_string(index=False)
    )

if __name__ == "__main__":

    print("MUTUAL FUND RECOMMENDER")
    risk = input("Enter Risk Appetite (Low / Moderate / High): ")

    recommend_funds(risk)
