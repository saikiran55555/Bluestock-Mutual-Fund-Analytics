"""
Bluestock Fintech - Capstone Project
DAY 3: Exploratory Data Analysis (EDA)
Author: Avala Sai Kiran
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
import warnings
warnings.filterwarnings('ignore')

RAW_PATH     = 'D:/data analytics course videos/Data Analytics course/project/Bluestock_Capstone/Data/Raw Data/'
REPORTS_PATH = 'D:/data analytics course videos/Data Analytics course/project/Bluestock_Capstone/reports/'

# Create reports folder if not exists
import os
os.makedirs(REPORTS_PATH, exist_ok=True)

print("="*50)
print("  BLUESTOCK - DAY 3: EDA ANALYSIS")
print("="*50)

# Load datasets
nav   = pd.read_csv(RAW_PATH + '02_nav_history.csv',        parse_dates=['date'])
aum   = pd.read_csv(RAW_PATH + '03_aum_by_fund_house.csv')
sip   = pd.read_csv(RAW_PATH + '04_monthly_sip_inflows.csv')
perf  = pd.read_csv(RAW_PATH + '07_scheme_performance.csv')
txn   = pd.read_csv(RAW_PATH + '08_investor_transactions.csv', parse_dates=['transaction_date'])
folio = pd.read_csv(RAW_PATH + '06_industry_folio_count.csv')
cat   = pd.read_csv(RAW_PATH + '05_category_inflows.csv')

print("All datasets loaded!")

# ── CHART 1: AUM by Fund House ────────────────────
print("\n[1/6] Creating AUM by Fund House chart...")
plt.figure(figsize=(12, 6))
aum_latest = aum.groupby('fund_house')['aum_crore'].sum().sort_values(ascending=False).head(10)
colors = ['#003f88','#e63946','#2a9d8f','#e9c46a','#f4a261',
          '#264653','#457b9d','#6d2e46','#9b5de5','#0077b6']
bars = plt.bar(range(len(aum_latest)), aum_latest.values / 100000,
               color=colors, edgecolor='white', width=0.7)
plt.xticks(range(len(aum_latest)),
           [n[:15] for n in aum_latest.index], rotation=45, ha='right')
plt.title('AUM by Fund House (₹ Lakh Crore)', fontsize=14, fontweight='bold', pad=15)
plt.ylabel('AUM (₹ Lakh Crore)')
plt.xlabel('Fund House')
for bar, val in zip(bars, aum_latest.values / 100000):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
             f'₹{val:.1f}', ha='center', va='bottom', fontsize=8, fontweight='bold')
plt.grid(True, axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(REPORTS_PATH + 'chart1_aum_by_fund_house.png', dpi=150)
plt.close()
print("✅ Chart 1 saved!")

# ── CHART 2: SIP Inflow Trend ─────────────────────
print("\n[2/6] Creating SIP Inflow Trend chart...")
plt.figure(figsize=(14, 6))
plt.plot(range(len(sip)), sip['sip_inflow_crore'],
         color='#003f88', linewidth=2.5, marker='o', markersize=4)
plt.fill_between(range(len(sip)), sip['sip_inflow_crore'],
                 alpha=0.15, color='#003f88')
plt.title('Monthly SIP Inflow Trend (₹ Crore) — 2022 to 2026',
          fontsize=14, fontweight='bold', pad=15)
plt.ylabel('SIP Inflow (₹ Crore)')
plt.xlabel('Month')
plt.axhline(y=31002, color='red', linestyle='--', alpha=0.7,
            label='Record: ₹31,002 Cr (Dec 2025)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(REPORTS_PATH + 'chart2_sip_inflow_trend.png', dpi=150)
plt.close()
print("✅ Chart 2 saved!")

# ── CHART 3: Transaction Type Distribution ────────
print("\n[3/6] Creating Transaction Distribution chart...")
txn_type = txn['transaction_type'].value_counts()
colors_pie = ['#003f88', '#e63946', '#2a9d8f']
plt.figure(figsize=(8, 8))
wedges, texts, autotexts = plt.pie(
    txn_type.values,
    labels=txn_type.index,
    autopct='%1.1f%%',
    colors=colors_pie,
    startangle=90,
    pctdistance=0.8
)
for t in autotexts:
    t.set_fontsize(12)
    t.set_fontweight('bold')
plt.title('Transaction Type Distribution\n(SIP vs Lumpsum vs Redemption)',
          fontsize=14, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig(REPORTS_PATH + 'chart3_transaction_types.png', dpi=150)
plt.close()
print("✅ Chart 3 saved!")

# ── CHART 4: Top 10 Funds by Sharpe Ratio ────────
print("\n[4/6] Creating Sharpe Ratio chart...")
top_sharpe = perf.nlargest(10, 'sharpe_ratio')[['scheme_name','sharpe_ratio']]
plt.figure(figsize=(12, 6))
bars = plt.barh(
    [n[:35] for n in top_sharpe['scheme_name']],
    top_sharpe['sharpe_ratio'],
    color='#2a9d8f', edgecolor='white', height=0.6
)
plt.axvline(x=1, color='red', linestyle='--',
            alpha=0.7, label='Sharpe = 1 (Good)')
plt.title('Top 10 Funds by Sharpe Ratio',
          fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Sharpe Ratio')
plt.legend()
plt.grid(True, axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig(REPORTS_PATH + 'chart4_sharpe_ratio.png', dpi=150)
plt.close()
print("✅ Chart 4 saved!")

# ── CHART 5: Transactions by State ───────────────
print("\n[5/6] Creating State Distribution chart...")
state_txn = txn.groupby('state')['amount_inr'].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(12, 6))
bars = plt.bar(range(len(state_txn)),
               state_txn.values / 1e7,
               color='#e63946', edgecolor='white', width=0.7)
plt.xticks(range(len(state_txn)), state_txn.index, rotation=45, ha='right')
plt.title('Top 10 States by SIP Investment Amount',
          fontsize=14, fontweight='bold', pad=15)
plt.ylabel('Total Investment (₹ Crore)')
plt.xlabel('State')
plt.grid(True, axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(REPORTS_PATH + 'chart5_state_distribution.png', dpi=150)
plt.close()
print("✅ Chart 5 saved!")

# ── CHART 6: Age Group Analysis ──────────────────
print("\n[6/6] Creating Age Group chart...")
age_sip = txn[txn['transaction_type']=='SIP'].groupby('age_group')['amount_inr'].mean()
plt.figure(figsize=(10, 6))
bars = plt.bar(age_sip.index, age_sip.values,
               color=['#003f88','#e63946','#2a9d8f','#e9c46a','#f4a261'],
               edgecolor='white', width=0.6)
for bar, val in zip(bars, age_sip.values):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50,
             f'₹{val:.0f}', ha='center', va='bottom',
             fontsize=10, fontweight='bold')
plt.title('Average SIP Amount by Age Group',
          fontsize=14, fontweight='bold', pad=15)
plt.ylabel('Average SIP Amount (₹)')
plt.xlabel('Age Group')
plt.grid(True, axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(REPORTS_PATH + 'chart6_age_group_sip.png', dpi=150)
plt.close()
print("✅ Chart 6 saved!")

# ── KEY FINDINGS ─────────────────────────────────
print("\n" + "="*50)
print("KEY EDA FINDINGS")
print("="*50)
print(f"1. Total SIP transactions: {len(txn[txn['transaction_type']=='SIP']):,}")
print(f"2. Top state by investment: {state_txn.index[0]}")
print(f"3. Best Sharpe ratio fund: {top_sharpe.iloc[0]['scheme_name'][:40]}")
print(f"4. Highest SIP inflow: ₹{sip['sip_inflow_crore'].max():,.0f} Crore")
print(f"5. Total unique investors: {txn['investor_id'].nunique():,}")

print("\n" + "="*50)
print("DAY 3 COMPLETE! ✅")
print(f"6 charts saved in reports folder!")
print("="*50)