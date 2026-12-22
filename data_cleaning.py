
import pandas as pd
import os
import glob

folder = os.path.join(os.path.dirname(__file__), "data", "raw")

files = glob.glob(os.path.join(folder, "*01_fund_master.csv"))

if files:
    df = pd.read_csv(files[0])

    print("Dataset Loaded Successfully!")
    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nDataset Shape:")
    print(df.shape)

    print("\nDataset Information:")
    df.info()
else:
    print("CSV file not found!")

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nFund Houses:")
print(df["fund_house"].value_counts())
output_folder = os.path.join(os.path.dirname(__file__), "data", "processed")
os.makedirs(output_folder, exist_ok=True)

df.to_csv(os.path.join(output_folder, "cleaned_fund_master.csv"), index=False)

print("\nCleaned Fund Master CSV saved successfully!")
files = glob.glob(os.path.join(folder, "*02_nav_history.csv"))

if files:
    nav_df = pd.read_csv(files[0])

    nav_df["date"] = pd.to_datetime(nav_df["date"], errors="coerce")

    print("\nInvalid Dates:")
    print(nav_df["date"].isna().sum())

    print("\nInvalid NAV Values:")
    print((nav_df["nav"] <= 0).sum())

    output_folder = os.path.join(os.path.dirname(__file__), "data", "processed")
    os.makedirs(output_folder, exist_ok=True)

    nav_df.to_csv(os.path.join(output_folder, "cleaned_nav_history.csv"), index=False)

    print("\nCleaned NAV History CSV saved successfully!")
files = glob.glob(os.path.join(folder, "*03_aum_by_fund_house.csv"))

if files:
    aum_df = pd.read_csv(files[0])

    print("\nAUM Dataset Loaded!")
    print(aum_df.head())

    print("\nDataset Shape:")
    print(aum_df.shape)

    print("\nDataset Information:")
    aum_df.info()

    print("\nDuplicate Rows:")
    print(aum_df.duplicated().sum())

    print("\nMissing Values:")
    print(aum_df.isnull().sum())
else:
    print("AUM file not found!")
    print("\nDuplicate Rows:")
print(aum_df.duplicated().sum())

print("\nInvalid AUM Values:")
print((aum_df["aum_crore"] < 0).sum())

print("\nInvalid Scheme Counts:")
print((aum_df["num_schemes"] < 0).sum())
files = glob.glob(os.path.join(folder, "*03_aum_by_fund_house.csv"))

if files:
    aum_df = pd.read_csv(files[0])

    print("\nAUM Dataset Loaded!")
    print(aum_df.head())

    print("\nDataset Shape:")
    print(aum_df.shape)

    print("\nDataset Information:")
    aum_df.info()

    print("\nDuplicate Rows:")
    print(aum_df.duplicated().sum())

    print("\nMissing Values:")
    print(aum_df.isnull().sum())

    print("\nInvalid AUM Values:")
    print((aum_df["aum_crore"] < 0).sum())

    print("\nInvalid Scheme Counts:")
    print((aum_df["num_schemes"] < 0).sum())

    aum_df["date"] = pd.to_datetime(aum_df["date"], errors="coerce")

    output_folder = os.path.join(os.path.dirname(__file__), "data", "processed")
    os.makedirs(output_folder, exist_ok=True)

    aum_df.to_csv(os.path.join(output_folder, "cleaned_aum_by_fund_house.csv"), index=False)

    print("\nCleaned AUM Dataset saved successfully!")

else:
    print("AUM file not found!")

remaining_datasets = {
    "04_monthly_sip_inflows.csv": "cleaned_monthly_sip_inflows.csv",
    "05_category_inflows.csv": "cleaned_category_inflows.csv",
    "06_industry_folio_count.csv": "cleaned_industry_folio_count.csv",
    "07_scheme_performance.csv": "cleaned_scheme_performance.csv",
    "08_investor_transactions.csv": "cleaned_investor_transactions.csv",
    "09_portfolio_holdings.csv": "cleaned_portfolio_holdings.csv",
    "10_benchmark_indices.csv": "cleaned_benchmark_indices.csv"
}

output_folder = os.path.join(os.path.dirname(__file__), "data", "processed")
os.makedirs(output_folder, exist_ok=True)

for filename, output_name in remaining_datasets.items():

    files = glob.glob(os.path.join(folder, "*" + filename))

    if files:
        df = pd.read_csv(files[0])

        print("\n================================")
        print("Dataset:", filename)
        print("================================")

        print("\nOriginal Shape:")
        print(df.shape)

        df.columns = df.columns.str.strip()

        for col in df.select_dtypes(include="object").columns:
            df[col] = df[col].str.strip()

        duplicate_count = df.duplicated().sum()
        print("\nDuplicate Rows:", duplicate_count)

        df = df.drop_duplicates()

        print("\nMissing Values:")
        print(df.isnull().sum())

        date_columns = [
            col for col in df.columns
            if "date" in col.lower()
        ]

        for col in date_columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")
            print("\nInvalid dates in", col, ":", df[col].isna().sum())

        print("\nFinal Shape:")
        print(df.shape)

        df.to_csv(
            os.path.join(output_folder, output_name),
            index=False
        )

        print("\nSaved:", output_name)

    else:
        print("\nFile not found:", filename)

print("\nALL REMAINING DATASETS PROCESSED!")