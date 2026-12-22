
import pandas as pd
import matplotlib.pyplot as plt
import os

project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_folder = os.path.join(project_folder, "data", "processed")
report_folder = os.path.join(project_folder, "reports")

performance = pd.read_csv(
    os.path.join(data_folder, "cleaned_scheme_performance.csv")
)

print("ADVANCED ANALYTICS STARTED")

print("\n1. TOP 10 FUNDS BY SHARPE RATIO")

top_sharpe = performance.sort_values(
    by="sharpe_ratio", ascending=False
).head(10)

print(top_sharpe[
    ["scheme_name", "sharpe_ratio", "risk_grade"]
].to_string(index=False))


print("\n2. LOWEST RISK FUNDS")

low_risk = performance.sort_values(
    by="std_dev_ann_pct"
).head(10)

print(low_risk[
    ["scheme_name", "std_dev_ann_pct", "risk_grade"]
].to_string(index=False))


print("\n3. HIGHEST ALPHA FUNDS")

top_alpha = performance.sort_values(
    by="alpha", ascending=False
).head(10)

print(top_alpha[
    ["scheme_name", "alpha", "return_3yr_pct"]
].to_string(index=False))


print("\n4. RISK METRICS SUMMARY")

risk_summary = performance.groupby("risk_grade").agg(
    average_return=("return_5yr_pct", "mean"),
    average_volatility=("std_dev_ann_pct", "mean"),
    average_sharpe=("sharpe_ratio", "mean"),
    average_beta=("beta", "mean"),
    average_drawdown=("max_drawdown_pct", "mean")
)

print(risk_summary.round(2))


print("\n5. RISK AND RETURN COMPARISON")

plt.figure(figsize=(10, 6))

plt.scatter(
    performance["std_dev_ann_pct"],
    performance["return_5yr_pct"]
)

plt.title("Risk vs Return Analysis")
plt.xlabel("Annualized Volatility (%)")
plt.ylabel("5-Year Return (%)")
plt.tight_layout()

plt.savefig(os.path.join(report_folder, "risk_vs_return.png"))
plt.show()


print("\n6. SHARPE RATIO CHART")

plt.figure(figsize=(10, 6))

top_sharpe.set_index("scheme_name")["sharpe_ratio"].plot(kind="bar")

plt.title("Top 10 Funds by Sharpe Ratio")
plt.xlabel("Mutual Fund")
plt.ylabel("Sharpe Ratio")
plt.xticks(rotation=75, ha="right")
plt.tight_layout()

plt.savefig(os.path.join(report_folder, "sharpe_ratio.png"))
plt.show()


risk_summary.to_csv(
    os.path.join(report_folder, "risk_metrics_summary.csv")
)

print("\nADVANCED ANALYTICS COMPLETED SUCCESSFULLY!")
