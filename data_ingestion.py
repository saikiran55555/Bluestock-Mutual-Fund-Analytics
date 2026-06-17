"""
Bluestock Fintech - Capstone Project
DAY 1: Data Ingestion - Load all 10 CSV files
Author: Avala Sai Kiran
"""

import pandas as pd
import os

# Path to your data folder
RAW_PATH = RAW_PATH = 'D:/data analytics course videos/Data Analytics course/project/Bluestock_Capstone/Data/Raw Data/'
PROCESSED_PATH = PROCESSED_PATH = 'D:/data analytics course videos/Data Analytics course/project/Bluestock_Capstone/Data/Raw Data/'

print("="*50)
print("  BLUESTOCK - DAY 1: DATA INGESTION")
print("="*50)

# Load all 10 datasets
print("\nLoading all 10 datasets...")

# 1. Fund Master
df1 = pd.read_csv(RAW_PATH + '01_fund_master.csv')
print(f"✅ Fund Master: {df1.shape}")

# 2. NAV History
df2 = pd.read_csv(RAW_PATH + '02_nav_history.csv')
print(f"✅ NAV History: {df2.shape}")

# 3. AUM by Fund House
df3 = pd.read_csv(RAW_PATH + '03_aum_by_fund_house.csv')
print(f"✅ AUM by Fund House: {df3.shape}")

# 4. Monthly SIP Inflows
df4 = pd.read_csv(RAW_PATH + '04_monthly_sip_inflows.csv')
print(f"✅ Monthly SIP Inflows: {df4.shape}")

# 5. Category Inflows
df5 = pd.read_csv(RAW_PATH + '05_category_inflows.csv')
print(f"✅ Category Inflows: {df5.shape}")

# 6. Industry Folio Count
df6 = pd.read_csv(RAW_PATH + '06_industry_folio_count.csv')
print(f"✅ Industry Folio Count: {df6.shape}")

# 7. Scheme Performance
df7 = pd.read_csv(RAW_PATH + '07_scheme_performance.csv')
print(f"✅ Scheme Performance: {df7.shape}")

# 8. Investor Transactions
df8 = pd.read_csv(RAW_PATH + '08_investor_transactions.csv')
print(f"✅ Investor Transactions: {df8.shape}")

# 9. Portfolio Holdings
df9 = pd.read_csv(RAW_PATH + '09_portfolio_holdings.csv')
print(f"✅ Portfolio Holdings: {df9.shape}")

# 10. Benchmark Indices
df10 = pd.read_csv(RAW_PATH + '10_benchmark_indices.csv')
print(f"✅ Benchmark Indices: {df10.shape}")

print("\n" + "="*50)
print("ALL 10 DATASETS LOADED SUCCESSFULLY!")
print("="*50)

# Print basic info for each
print("\n--- DATASET SUMMARY ---")
datasets = {
    'Fund Master'         : df1,
    'NAV History'         : df2,
    'AUM by Fund House'   : df3,
    'Monthly SIP'         : df4,
    'Category Inflows'    : df5,
    'Folio Count'         : df6,
    'Scheme Performance'  : df7,
    'Investor Transactions': df8,
    'Portfolio Holdings'  : df9,
    'Benchmark Indices'   : df10,
}

total_rows = 0
for name, df in datasets.items():
    print(f"{name:25} | Rows: {df.shape[0]:6} | Columns: {df.shape[1]}")
    total_rows += df.shape[0]

print(f"\nTotal rows across all datasets: {total_rows:,}")
print("\nDay 1 Complete! ✅")