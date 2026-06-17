"""
Bluestock Fintech - Capstone Project
DAY 6: Advanced Analytics + Risk Metrics
Author: Avala Sai Kiran
"""

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

RAW_PATH     = 'D:/data analytics course videos/Data Analytics course/project/Bluestock_Capstone/Data/Raw Data/'
REPORTS_PATH = 'D:/data analytics course videos/Data Analytics course/project/Bluestock_Capstone/reports/'

print("="*60)
print("   BLUESTOCK - DAY 6: ADVANCED RISK ANALYTICS")
print("="*60)

# ── TASK 1: Load Data ─────────────────────────────
print("\n[Step 1/3] Loading datasets...")
holdings     = pd.read_csv(RAW_PATH + '09_portfolio_holdings.csv')
transactions = pd.read_csv(RAW_PATH + '08_investor_transactions.csv')
print(f"✅ Holdings loaded: {holdings.shape}")
print(f"✅ Transactions loaded: {transactions.shape}")

# ── TASK 2: Sector HHI ───────────────────────────
print("\n[Step 2/3] Computing Sector Concentration Risk (HHI)...")

sector_weights         = holdings.groupby(['amfi_code','sector'])['weight_pct'].sum().reset_index()
sector_weights['weight_sq'] = sector_weights['weight_pct'] ** 2
hhi_df = sector_weights.groupby('amfi_code')['weight_sq'].sum().reset_index()
hhi_df.columns = ['amfi_code','HHI']
hhi_df.to_csv(REPORTS_PATH + 'sector_concentration_hhi.csv', index=False)

max_hhi = hhi_df.loc[hhi_df['HHI'].idxmax()]
min_hhi = hhi_df.loc[hhi_df['HHI'].idxmin()]

print(f"✅ HHI saved to sector_concentration_hhi.csv")
print(f"   Most Concentrated Fund: AMFI {int(max_hhi['amfi_code'])} | HHI: {max_hhi['HHI']:.2f}")
print(f"   Most Diversified Fund:  AMFI {int(min_hhi['amfi_code'])} | HHI: {min_hhi['HHI']:.2f}")

# ── TASK 3: SIP Churn Analysis ────────────────────
print("\n[Step 3/3] Analyzing Investor Churn Risk...")

transactions['transaction_date'] = pd.to_datetime(transactions['transaction_date'])
transactions = transactions.sort_values(['investor_id','amfi_code','transaction_date'])

sip_tx = transactions[transactions['transaction_type'] == 'SIP'].copy()
sip_tx['prev_date'] = sip_tx.groupby(['investor_id','amfi_code'])['transaction_date'].shift(1)
sip_tx['days_gap']  = (sip_tx['transaction_date'] - sip_tx['prev_date']).dt.days

churn_flagged = sip_tx[sip_tx['days_gap'] > 35]
churn_flagged.to_csv(REPORTS_PATH + 'flagged_churn_investors.csv', index=False)

total_sip       = len(sip_tx)
breach_count    = len(churn_flagged)
unique_at_risk  = churn_flagged['investor_id'].nunique()

print(f"✅ Churn analysis saved to flagged_churn_investors.csv")
print(f"   Total SIP transactions: {total_sip:,}")
print(f"   Gaps > 35 days found:   {breach_count:,}")
print(f"   At-risk investors:      {unique_at_risk:,}")

print("\n" + "="*60)
print("DAY 6 COMPLETE! ✅")
print("Files saved:")
print("  ✅ sector_concentration_hhi.csv")
print("  ✅ flagged_churn_investors.csv")
print("="*60)