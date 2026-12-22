
# Mutual Fund Analytics - Data Dictionary

## 1. Fund Master
Stores basic information about mutual fund schemes.

| Column | Description |
|---|---|
| amfi_code | Unique scheme identification code |
| fund_house | Name of the fund house |
| scheme_name | Mutual fund scheme name |
| category | Fund category |
| sub_category | Fund sub-category |
| plan | Direct or Regular plan |
| launch_date | Scheme launch date |
| benchmark | Benchmark index |
| expense_ratio_pct | Expense ratio percentage |
| exit_load_pct | Exit load percentage |
| min_sip_amount | Minimum SIP amount |
| min_lumpsum_amount | Minimum lump sum investment |
| fund_manager | Fund manager name |
| risk_category | Risk category |
| sebi_category_code | SEBI category code |

## 2. NAV History
Stores historical Net Asset Value information.

| Column | Description |
|---|---|
| amfi_code | Scheme identification code |
| date | NAV date |
| nav | Net Asset Value |

## 3. AUM by Fund House
Stores Assets Under Management details.

| Column | Description |
|---|---|
| date | Record date |
| fund_house | Fund house name |
| aum_lakh_crore | AUM in lakh crore |
| aum_crore | AUM in crore |
| num_schemes | Number of schemes |

## 4. Monthly SIP Inflows
Stores monthly Systematic Investment Plan details.

| Column | Description |
|---|---|
| month | Reporting month |
| sip_inflow_crore | SIP inflow amount |
| active_sip_accounts_crore | Active SIP accounts |
| new_sip_accounts_lakh | New SIP accounts |
| sip_aum_lakh_crore | SIP AUM |
| yoy_growth_pct | Year-on-year growth percentage |

## 5. Category Inflows
Stores investment inflows by mutual fund category.

| Column | Description |
|---|---|
| month | Reporting month |
| category | Fund category |
| net_inflow_crore | Net inflow amount |

## 6. Industry Folio Count
Stores industry-level investor folio information.

| Column | Description |
|---|---|
| month | Reporting month |
| total_folios_crore | Total folios |
| equity_folios_crore | Equity folios |
| debt_folios_crore | Debt folios |
| hybrid_folios_crore | Hybrid folios |
| others_folios_crore | Other folios |

## 7. Scheme Performance
Stores mutual fund performance and risk metrics.

| Column | Description |
|---|---|
| amfi_code | Scheme identification code |
| scheme_name | Scheme name |
| fund_house | Fund house name |
| category | Fund category |
| plan | Investment plan |
| return_1yr_pct | One-year return |
| return_3yr_pct | Three-year return |
| return_5yr_pct | Five-year return |
| benchmark_3yr_pct | Three-year benchmark return |
| alpha | Excess return measure |
| beta | Market sensitivity |
| sharpe_ratio | Risk-adjusted return |
| sortino_ratio | Downside risk-adjusted return |
| std_dev_ann_pct | Annualized standard deviation |
| max_drawdown_pct | Maximum peak-to-trough decline |
| aum_crore | Assets under management |
| expense_ratio_pct | Expense ratio |
| morningstar_rating | Morningstar rating |
| risk_grade | Risk grade |

## 8. Investor Transactions
Stores investor transaction details.

| Column | Description |
|---|---|
| investor_id | Investor identification |
| transaction_date | Transaction date |
| amfi_code | Scheme identification code |
| transaction_type | Transaction type |
| amount_inr | Transaction amount |
| state | Investor state |
| city | Investor city |
| city_tier | City classification |
| age_group | Investor age group |
| gender | Investor gender |
| annual_income_lakh | Annual income |
| payment_mode | Payment method |
| kyc_status | KYC verification status |

## 9. Portfolio Holdings
Stores stock holdings of mutual fund schemes.

| Column | Description |
|---|---|
| amfi_code | Scheme identification code |
| stock_symbol | Stock symbol |
| stock_name | Stock name |
| sector | Industry sector |
| weight_pct | Portfolio weight percentage |
| market_value_cr | Market value |
| current_price_inr | Current stock price |
| portfolio_date | Portfolio reporting date |

## 10. Benchmark Indices
Stores historical benchmark index values.

| Column | Description |
|---|---|
| date | Index date |
| index_name | Benchmark index name |
| close_value | Closing index value |

## 11. Star Schema Tables

### 11.1 dim_fund
Stores mutual fund details for analysis.

| Column | Description |
|---|---|
| fund_key | Unique fund key |
| amfi_code | Scheme identification code |
| scheme_name | Mutual fund scheme name |
| fund_house | Fund house name |
| category | Fund category |
| sub_category | Fund sub-category |
| plan | Direct or Regular plan |
| risk_category | Risk category |

### 11.2 dim_date
Stores date information for time-based analysis.

| Column | Description |
|---|---|
| date_key | Unique date key |
| date | Calendar date |
| year | Year |
| month | Month number |
| quarter | Quarter |
| day | Day of month |

### 11.3 fact_nav
Stores historical NAV values linked to funds and dates.

| Column | Description |
|---|---|
| fund_key | Reference to dim_fund |
| date_key | Reference to dim_date |
| nav | Net Asset Value |

### 11.4 fact_transactions
Stores investor transaction details.

| Column | Description |
|---|---|
| transaction_id | Unique transaction ID |
| fund_key | Reference to dim_fund |
| date_key | Reference to dim_date |
| investor_id | Investor identification |
| transaction_type | Transaction type |
| amount_inr | Transaction amount |
| state | Investor state |
| city | Investor city |

### 11.5 fact_performance
Stores fund performance and risk metrics.

| Column | Description |
|---|---|
| fund_key | Reference to dim_fund |
| return_1yr_pct | One-year return |
| return_3yr_pct | Three-year return |
| return_5yr_pct | Five-year return |
| alpha | Excess return measure |
| beta | Market sensitivity |
| sharpe_ratio | Risk-adjusted return |
| sortino_ratio | Downside risk-adjusted return |
| std_dev_ann_pct | Annualized standard deviation |
| max_drawdown_pct | Maximum peak-to-trough decline |
| aum_crore | Assets under management |

### 11.6 fact_aum
Stores Assets Under Management details by date and fund house.

| Column | Description |
|---|---|
| date_key | Reference to dim_date |
| fund_house | Fund house name |
| aum_lakh_crore | AUM in lakh crore |
| aum_crore | AUM in crore |
| num_schemes | Number of schemes |
