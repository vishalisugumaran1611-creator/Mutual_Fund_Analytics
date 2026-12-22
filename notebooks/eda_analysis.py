
import pandas as pd
import os

project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_folder = os.path.join(project_folder, "data", "processed")

funds = pd.read_csv(os.path.join(data_folder, "cleaned_fund_master.csv"))
performance = pd.read_csv(os.path.join(data_folder, "cleaned_scheme_performance.csv"))
nav = pd.read_csv(os.path.join(data_folder, "cleaned_nav_history.csv"))
transactions = pd.read_csv(os.path.join(data_folder, "cleaned_investor_transactions.csv"))

print("DATASETS LOADED SUCCESSFULLY")

print("\nFund Master:", funds.shape)
print("Scheme Performance:", performance.shape)
print("NAV History:", nav.shape)
print("Investor Transactions:", transactions.shape)

print("\nFund Master Preview:")
print(funds.head())

print("\nScheme Performance Preview:")
print(performance.head())

print("\nTOP 10 FUNDS - 5 YEAR RETURNS")

top_funds = performance.sort_values(
    by="return_5yr_pct",
    ascending=False
)

print(top_funds[
    ["scheme_name", "fund_house", "return_5yr_pct"]
].head(10).to_string(index=False))

print("\nAVERAGE RETURNS BY CATEGORY")

category_returns = performance.groupby("category")[
    ["return_1yr_pct", "return_3yr_pct", "return_5yr_pct"]
].mean()

print(category_returns)

import matplotlib.pyplot as plt

category_returns = performance.groupby("category")["return_5yr_pct"].mean()

plt.figure(figsize=(12, 6))
category_returns.sort_values().plot(kind="bar")

plt.title("Average 5-Year Returns by Mutual Fund Category")
plt.xlabel("Fund Category")
plt.ylabel("Average 5-Year Return (%)")
plt.xticks(rotation=45)
plt.tight_layout()

chart_folder = os.path.join(project_folder, "reports")
plt.savefig(os.path.join(chart_folder, "category_returns.png"))

plt.show()

print("Category Returns Chart Saved Successfully!")

print("\nRISK ANALYSIS")

risk_analysis = performance.groupby("risk_grade").agg(
    total_funds=("scheme_name", "count"),
    average_return=("return_5yr_pct", "mean"),
    average_sharpe=("sharpe_ratio", "mean"),
    average_beta=("beta", "mean")
)

print(risk_analysis.round(2))
plt.figure(figsize=(10, 6))

risk_analysis["average_return"].plot(kind="bar")

plt.title("Average 5-Year Returns by Risk Grade")
plt.xlabel("Risk Grade")
plt.ylabel("Average Return (%)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(os.path.join(chart_folder, "risk_analysis.png"))
plt.show()

print("Risk Analysis Chart Saved Successfully!")

print("\nINVESTOR ANALYSIS")

print("\n1. Investor Count by Gender")

gender_analysis = transactions.groupby("gender")["investor_id"].nunique()
print(gender_analysis)

print("\n2. Investor Count by Age Group")

age_analysis = transactions.groupby("age_group")["investor_id"].nunique()
print(age_analysis)

print("\n3. Top 10 Cities by Transactions")

city_analysis = transactions.groupby("city")["amount_inr"].sum().sort_values(ascending=False).head(10)
print(city_analysis)
plt.figure(figsize=(8, 5))

gender_analysis.plot(kind="bar")

plt.title("Investor Distribution by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Investors")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(os.path.join(chart_folder, "gender_analysis.png"))
plt.show()

print("Gender Chart Saved Successfully!")
plt.figure(figsize=(8, 5))

age_analysis.plot(kind="bar")

plt.title("Investor Distribution by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Number of Investors")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(os.path.join(chart_folder, "age_analysis.png"))
plt.show()

print("Age Analysis Chart Saved Successfully!")
plt.figure(figsize=(10, 6))

city_analysis.sort_values().plot(kind="barh")

plt.title("Top 10 Cities by Transaction Amount")
plt.xlabel("Transaction Amount (INR)")
plt.ylabel("City")
plt.tight_layout()

plt.savefig(os.path.join(chart_folder, "city_analysis.png"))
plt.show()

print("City Analysis Chart Saved Successfully!")
print("\nNAV ANALYSIS")

nav["date"] = pd.to_datetime(nav["date"])

print("\nNAV Summary:")
print(nav["nav"].describe())

print("\nHighest NAV:")
print(nav.loc[nav["nav"].idxmax()])
plt.figure(figsize=(10, 6))

plt.hist(nav["nav"], bins=30)

plt.title("Distribution of Mutual Fund NAV")
plt.xlabel("NAV Value")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig(os.path.join(chart_folder, "nav_distribution.png"))
plt.show()

print("NAV Chart Saved Successfully!")

print("\n========== TRANSACTION ANALYSIS ==========")

transaction_summary = transactions.groupby("transaction_type").agg(
    total_transactions=("investor_id", "count"),
    total_amount=("amount_inr", "sum")
)

print("\nTransaction Type Summary:")
print(transaction_summary)

payment_analysis = transactions.groupby("payment_mode")["amount_inr"].sum()

print("\nPayment Mode Analysis:")
print(payment_analysis)

state_analysis = transactions.groupby("state")["amount_inr"].sum().sort_values(ascending=False).head(10)

print("\nTop 10 States by Investment:")
print(state_analysis)


print("\n========== FUND HOUSE ANALYSIS ==========")

fund_house_analysis = funds.groupby("fund_house").agg(
    total_schemes=("scheme_name", "count")
).sort_values(by="total_schemes", ascending=False)

print(fund_house_analysis)


print("\n========== CORRELATION ANALYSIS ==========")

numeric_data = performance.select_dtypes(include="number")

correlation = numeric_data.corr()

print(correlation.round(2))


print("\n========== EDA CHARTS ==========")

plt.figure(figsize=(10, 6))
transaction_summary["total_amount"].plot(kind="bar")
plt.title("Transaction Amount by Type")
plt.xlabel("Transaction Type")
plt.ylabel("Total Amount (INR)")
plt.tight_layout()
plt.savefig(os.path.join(chart_folder, "transaction_analysis.png"))
plt.show()

plt.figure(figsize=(10, 6))
fund_house_analysis["total_schemes"].plot(kind="bar")
plt.title("Number of Schemes by Fund House")
plt.xlabel("Fund House")
plt.ylabel("Number of Schemes")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(os.path.join(chart_folder, "fund_house_analysis.png"))
plt.show()

plt.figure(figsize=(12, 8))
plt.imshow(correlation, cmap="coolwarm", aspect="auto")
plt.colorbar(label="Correlation")
plt.xticks(range(len(correlation.columns)), correlation.columns, rotation=90)
plt.yticks(range(len(correlation.columns)), correlation.columns)
plt.title("Mutual Fund Performance Correlation")
plt.tight_layout()
plt.savefig(os.path.join(chart_folder, "correlation_analysis.png"))
plt.show()

print("\nALL REMAINING EDA ANALYSIS COMPLETED!")
