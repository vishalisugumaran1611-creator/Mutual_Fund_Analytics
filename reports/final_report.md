# MUTUAL FUND ANALYTICS
## Final Project Report

### 1. Introduction

Mutual funds have become a popular investment option for people who want to grow their savings. However, choosing the right mutual fund can be difficult because there are many schemes available, each with different returns and risk levels.

This project, Mutual Fund Analytics, focuses on studying mutual fund data and understanding how different schemes perform. It uses data analysis techniques to compare funds, study investment trends and identify important risk factors.

### 2. Objectives of the Project

The main objectives of this project are:

- To collect and organize mutual fund datasets.
- To clean the data and handle data quality issues.
- To store the cleaned data in an SQLite database.
- To analyse fund performance and investment trends.
- To compare mutual funds based on returns and risk.
- To study investor transactions and portfolio information.
- To present the findings using charts and reports.

### 3. Dataset Description

The project uses 10 datasets related to mutual funds.

The datasets include:

1. Fund Master
2. NAV History
3. AUM by Fund House
4. Monthly SIP Inflows
5. Category Inflows
6. Industry Folio Count
7. Scheme Performance
8. Investor Transactions
9. Portfolio Holdings
10. Benchmark Indices

These datasets contain information about mutual fund schemes, NAV values, investment transactions, fund performance and market benchmarks.

### 4. Tools and Technologies Used

The following tools and technologies were used:

- **Python:** Used for data cleaning and analysis.
- **Pandas:** Used to read, clean and analyse datasets.
- **Matplotlib:** Used to create charts and visualizations.
- **SQLite:** Used to store and manage the datasets.
- **SQL:** Used to retrieve information from the database.
- **Visual Studio Code:** Used as the development environment.

### 5. Data Cleaning

Data cleaning was performed before starting the analysis.

The main cleaning activities included:

- Checking for duplicate records.
- Identifying missing values.
- Checking date formats.
- Validating numerical values.
- Preparing cleaned datasets for further analysis.

After cleaning, the datasets were saved in the processed data folder.

A total of 10 datasets were processed. The Scheme Performance dataset contained 40 records, while the NAV History dataset contained 46,000 records.

### 6. Database Design and SQL Analysis

An SQLite database was created to store the cleaned datasets.

Ten tables were created based on the available datasets. The data was loaded into the database successfully.

A total of 87,523 records were loaded across the 10 tables.

SQL queries were written to perform different operations, such as:

- Listing mutual fund schemes.
- Finding the number of schemes under each fund house.
- Identifying funds with higher returns.
- Comparing average returns by category.
- Studying portfolio values by sector.
- Analysing investor transactions.
- Retrieving the latest NAV values.

### 7. Exploratory Data Analysis

Exploratory Data Analysis (EDA) was performed to understand the datasets and identify useful patterns.

The analysis covered the following areas:

**Fund Performance Analysis**

The mutual fund schemes were compared based on their five-year returns. Among the analysed schemes, ABSL Small Cap Fund – Regular – Growth recorded a five-year return of 23.80%.

**Category Analysis**

Different mutual fund categories were compared using their average five-year returns. Small Cap funds recorded the highest average return of 21.90% among the analysed categories.

**Investor Analysis**

Investor information was studied based on gender, age group and city. This helped understand the distribution of investor transactions.

**NAV Analysis**

The NAV dataset was analysed to understand its distribution and identify the highest recorded NAV value.

**Transaction Analysis**

Investor transactions were grouped by transaction type, payment mode and state to understand transaction patterns.

### 8. Advanced Analytics and Risk Analysis

Advanced analysis was performed to understand the relationship between mutual fund returns and investment risk.

The following metrics were studied:

- **Sharpe Ratio:** Used to understand risk-adjusted returns.
- **Beta:** Used to measure a fund's sensitivity to market movements.
- **Alpha:** Used to measure performance relative to a benchmark.
- **Standard Deviation:** Used to understand return fluctuations.
- **Maximum Drawdown:** Used to measure the largest decline from a previous peak.

The top funds based on Sharpe Ratio, funds with lower volatility and funds with higher alpha were also identified.

Risk and return comparison was presented using a scatter plot. A separate chart was created to compare the top funds based on their Sharpe Ratio.

### 9. Data Visualizations

Charts were created to make the analysis easier to understand.

The project includes visualizations for:

- Category-wise fund returns.
- Risk analysis.
- Gender distribution.
- Age group distribution.
- City-wise transaction amounts.
- NAV distribution.
- Transaction analysis.
- Fund house analysis.
- Correlation analysis.
- Risk versus return comparison.
- Top funds by Sharpe Ratio.

These charts help present the findings in a clear and understandable way.

### 10. Key Findings

Some important observations from the analysis are:

1. Small Cap funds showed the highest average five-year returns among the analysed categories.
2. Different funds showed different levels of volatility and risk.
3. Sharpe Ratio helped compare funds based on risk-adjusted performance.
4. Investor transaction amounts varied across different cities.
5. NAV values showed a wide range across the available records.
6. SQL made it easier to retrieve and compare information from different datasets.

These findings describe the available dataset and should not be treated as a guarantee of future investment performance.

### 11. Challenges Faced

During the project, a few challenges were faced:

- Understanding the structure of multiple CSV files.
- Checking and cleaning the datasets.
- Managing large datasets.
- Creating database tables and loading records.
- Writing SQL queries.
- Understanding different financial risk metrics.
- Creating meaningful charts from the analysis.

Working through these challenges helped improve practical knowledge of Python, SQL and data analysis.

### 12. Conclusion

The Mutual Fund Analytics project provided an opportunity to work with real-world-style financial datasets and understand the different stages involved in data analysis.

The project covered data cleaning, database creation, SQL queries, exploratory data analysis and advanced risk analysis.

Through this work, I gained practical experience in using Python, Pandas, Matplotlib and SQLite. I also developed a better understanding of mutual fund performance and investment-related metrics.

Overall, this project helped me improve my technical skills and understand how data analysis can be used to study financial information.

### 13. Future Improvements

The project can be improved further by:

- Developing an interactive Power BI dashboard.
- Adding more recent mutual fund data.
- Automating the data collection process.
- Adding more detailed performance comparisons.
- Improving the presentation of analytical results.

**Project Title:** Mutual Fund Analytics  
**Domain:** Data Analytics  
**Tools:** Python, Pandas, Matplotlib, SQL and SQLite