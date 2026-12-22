
-- QUERY 1: Top 5 Funds by AUM
SELECT
    f.scheme_name,
    f.fund_house,
    p.aum_crore
FROM dim_fund f
JOIN fact_performance p
ON f.fund_key = p.fund_key
ORDER BY p.aum_crore DESC
LIMIT 5;


-- QUERY 2: Monthly Average NAV
SELECT
    d.year,
    d.month,
    d.month_name,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_date d
ON n.date_key = d.date_key
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;


-- QUERY 3: SIP Year-on-Year Growth
SELECT
    month,
    sip_inflow_crore,
    yoy_growth_pct
FROM monthly_sip_inflows
ORDER BY month;


-- QUERY 4: Transactions by State
SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;


-- QUERY 5: Funds with Expense Ratio Below 1%
SELECT
    scheme_name,
    fund_house,
    category,
    expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct;


-- QUERY 6: Top 10 Funds by 5-Year Returns
SELECT
    f.scheme_name,
    f.category,
    p.return_5yr_pct
FROM dim_fund f
JOIN fact_performance p
ON f.fund_key = p.fund_key
ORDER BY p.return_5yr_pct DESC
LIMIT 10;


-- QUERY 7: Average Returns by Category
SELECT
    f.category,
    ROUND(AVG(p.return_3yr_pct), 2) AS average_3yr_return,
    ROUND(AVG(p.return_5yr_pct), 2) AS average_5yr_return
FROM dim_fund f
JOIN fact_performance p
ON f.fund_key = p.fund_key
GROUP BY f.category
ORDER BY average_5yr_return DESC;


-- QUERY 8: Risk Category Analysis
SELECT
    f.risk_category,
    COUNT(*) AS total_funds,
    ROUND(AVG(p.return_5yr_pct), 2) AS average_5yr_return,
    ROUND(AVG(p.std_dev_ann_pct), 2) AS average_volatility
FROM dim_fund f
JOIN fact_performance p
ON f.fund_key = p.fund_key
GROUP BY f.risk_category;


-- QUERY 9: Transactions by Transaction Type
SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount DESC;


-- QUERY 10: Latest Benchmark Index Values
SELECT
    index_name,
    date,
    close_value
FROM benchmark_indices
WHERE date = (
    SELECT MAX(date)
    FROM benchmark_indices
)
ORDER BY close_value DESC;
