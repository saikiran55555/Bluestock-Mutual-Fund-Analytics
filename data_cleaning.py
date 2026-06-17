"""
Bluestock Fintech - Capstone Project
DAY 2: Data Cleaning + SQL Database
Author: Avala Sai Kiran
"""

import pandas as pd
import numpy as np
import sqlite3
import os

RAW_PATH = 'D:/data analytics course videos/Data Analytics course/project/Bluestock_Capstone/Data/Raw Data/'
DB_PATH  = 'D:/data analytics course videos/Data Analytics course/project/Bluestock_Capstone/Data/'

print("="*50)
print("  BLUESTOCK - DAY 2: DATA CLEANING")
print("="*50)

# ── 1. Clean NAV History ──────────────────────────
print("\n[1/5] Cleaning NAV History...")
nav = pd.read_csv(RAW_PATH + '02_nav_history.csv')
nav['date'] = pd.to_datetime(nav['date'])
nav = nav.sort_values(['amfi_code','date'])
nav = nav.drop_duplicates()
nav = nav[nav['nav'] > 0]
nav = nav.dropna()
print(f"✅ NAV History cleaned: {nav.shape}")

# ── 2. Clean Investor Transactions ───────────────
print("\n[2/5] Cleaning Investor Transactions...")
txn = pd.read_csv(RAW_PATH + '08_investor_transactions.csv')
txn['transaction_date'] = pd.to_datetime(txn['transaction_date'])
txn = txn[txn['amount_inr'] > 0]
txn = txn.drop_duplicates()
txn = txn.dropna(subset=['investor_id','amfi_code'])
print(f"✅ Transactions cleaned: {txn.shape}")

# ── 3. Clean Scheme Performance ──────────────────
print("\n[3/5] Cleaning Scheme Performance...")
perf = pd.read_csv(RAW_PATH + '07_scheme_performance.csv')
perf = perf.dropna(subset=['amfi_code'])
print(f"✅ Performance cleaned: {perf.shape}")

# ── 4. Clean Fund Master ─────────────────────────
print("\n[4/5] Cleaning Fund Master...")
funds = pd.read_csv(RAW_PATH + '01_fund_master.csv')
funds = funds.drop_duplicates(subset=['amfi_code'])
funds = funds.dropna(subset=['amfi_code'])
print(f"✅ Fund Master cleaned: {funds.shape}")

# ── 5. Clean Benchmark Indices ───────────────────
print("\n[5/5] Cleaning Benchmark Indices...")
bench = pd.read_csv(RAW_PATH + '10_benchmark_indices.csv')
bench['date'] = pd.to_datetime(bench['date'])
bench = bench.drop_duplicates()
bench = bench.dropna()
print(f"✅ Benchmark cleaned: {bench.shape}")

# ── 6. Create SQLite Database ─────────────────────
print("\n Creating SQLite Database...")
conn = sqlite3.connect(DB_PATH + 'bluestock_mf.db')

nav.to_sql('fact_nav',          conn, if_exists='replace', index=False)
txn.to_sql('fact_transactions', conn, if_exists='replace', index=False)
perf.to_sql('fact_performance', conn, if_exists='replace', index=False)
funds.to_sql('dim_fund',        conn, if_exists='replace', index=False)
bench.to_sql('fact_benchmark',  conn, if_exists='replace', index=False)

conn.close()
print("✅ Database created: bluestock_mf.db")

# ── 7. Run 5 SQL Queries ──────────────────────────
print("\n Running SQL Queries...")
conn = sqlite3.connect(DB_PATH + 'bluestock_mf.db')

print("\n--- Query 1: Top 5 Funds by Sharpe Ratio ---")
q1 = pd.read_sql("""
    SELECT scheme_name, fund_house, sharpe_ratio
    FROM fact_performance
    ORDER BY sharpe_ratio DESC
    LIMIT 5
""", conn)
print(q1.to_string())

print("\n--- Query 2: Total Transactions by Type ---")
q2 = pd.read_sql("""
    SELECT transaction_type,
           COUNT(*) as count,
           SUM(amount_inr) as total_amount
    FROM fact_transactions
    GROUP BY transaction_type
""", conn)
print(q2.to_string())

print("\n--- Query 3: Average NAV per Fund ---")
q3 = pd.read_sql("""
    SELECT amfi_code,
           ROUND(AVG(nav),2) as avg_nav,
           ROUND(MIN(nav),2) as min_nav,
           ROUND(MAX(nav),2) as max_nav
    FROM fact_nav
    GROUP BY amfi_code
    LIMIT 5
""", conn)
print(q3.to_string())

print("\n--- Query 4: Transactions by State ---")
q4 = pd.read_sql("""
    SELECT state,
           COUNT(*) as transactions,
           ROUND(SUM(amount_inr)/1000000,2) as total_crore
    FROM fact_transactions
    GROUP BY state
    ORDER BY total_crore DESC
    LIMIT 5
""", conn)
print(q4.to_string())

print("\n--- Query 5: Funds with Expense Ratio < 1% ---")
q5 = pd.read_sql("""
    SELECT scheme_name, expense_ratio_pct
    FROM dim_fund
    WHERE expense_ratio_pct < 1.0
    ORDER BY expense_ratio_pct ASC
    LIMIT 5
""", conn)
print(q5.to_string())

conn.close()

print("\n" + "="*50)
print("DAY 2 COMPLETE! ✅")
print("Database saved: bluestock_mf.db")
print("="*50)