"""
Bluestock Fintech - Capstone Project
DAY 4: Fund Performance Analytics
Author: Avala Sai Kiran
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

RAW_PATH     = 'D:/data analytics course videos/Data Analytics course/project/Bluestock_Capstone/Data/Raw Data/'
REPORTS_PATH = 'D:/data analytics course videos/Data Analytics course/project/Bluestock_Capstone/reports/'

print("="*50)
print("  BLUESTOCK - DAY 4: PERFORMANCE ANALYTICS")
print("="*50)

# Load data
nav   = pd.read_csv(RAW_PATH + '02_nav_history.csv', parse_dates=['date'])
perf  = pd.read_csv(RAW_PATH + '07_scheme_performance.csv')
bench = pd.read_csv(RAW_PATH + '10_benchmark_indices.csv', parse_dates=['date'])
funds = pd.read_csv(RAW_PATH + '01_fund_master.csv')
print("Datasets loaded!")

# ── TASK 1: Daily Returns ─────────────────────────
print("\n[1/5] Computing daily returns...")
nav = nav.sort_values(['amfi_code','date'])
nav['daily_return'] = nav.groupby('amfi_code')['nav'].pct_change()
nav = nav.dropna(subset=['daily_return'])
print(f"✅ Daily returns computed for {nav['amfi_code'].nunique()} funds")

# ── TASK 2: CAGR Calculation ──────────────────────
print("\n[2/5] Computing CAGR...")
cagr_rows = []
for code, grp in nav.groupby('amfi_code'):
    grp = grp.sort_values('date')
    if len(grp) < 252:
        continue
    nav_start = grp.iloc[0]['nav']
    nav_end   = grp.iloc[-1]['nav']
    n_years   = len(grp) / 252
    cagr      = (nav_end / nav_start) ** (1 / n_years) - 1
    cagr_rows.append({
        'amfi_code' : code,
        'nav_start' : round(nav_start, 2),
        'nav_end'   : round(nav_end, 2),
        'cagr_pct'  : round(cagr * 100, 2),
        'n_years'   : round(n_years, 1)
    })

cagr_df = pd.DataFrame(cagr_rows)
cagr_df.to_csv(REPORTS_PATH + 'cagr_report.csv', index=False)
print(f"✅ CAGR computed for {len(cagr_df)} funds")
print(f"   Best CAGR: {cagr_df['cagr_pct'].max():.2f}%")
print(f"   Avg CAGR:  {cagr_df['cagr_pct'].mean():.2f}%")

# ── TASK 3: Sharpe Ratio ──────────────────────────
print("\n[3/5] Computing Sharpe Ratio...")
rf_daily = 0.065 / 252
sharpe_rows = []
for code, grp in nav.groupby('amfi_code'):
    returns = grp['daily_return'].values
    if len(returns) < 30:
        continue
    excess  = returns - rf_daily
    sharpe  = (excess.mean() / excess.std()) * np.sqrt(252)
    sharpe_rows.append({
        'amfi_code'    : code,
        'sharpe_ratio' : round(sharpe, 4),
        'avg_return'   : round(returns.mean() * 252 * 100, 2),
        'volatility'   : round(returns.std() * np.sqrt(252) * 100, 2)
    })

sharpe_df = pd.DataFrame(sharpe_rows)
sharpe_df.to_csv(REPORTS_PATH + 'sharpe_values.csv', index=False)
print(f"✅ Sharpe computed for {len(sharpe_df)} funds")
print(f"   Best Sharpe: {sharpe_df['sharpe_ratio'].max():.4f}")

# ── TASK 4: Max Drawdown ──────────────────────────
print("\n[4/5] Computing Max Drawdown...")
drawdown_rows = []
for code, grp in nav.groupby('amfi_code'):
    grp = grp.sort_values('date')
    rolling_max = grp['nav'].cummax()
    drawdown    = (grp['nav'] - rolling_max) / rolling_max
    max_dd      = drawdown.min()
    drawdown_rows.append({
        'amfi_code'       : code,
        'max_drawdown_pct': round(max_dd * 100, 2)
    })

drawdown_df = pd.DataFrame(drawdown_rows)
drawdown_df.to_csv(REPORTS_PATH + 'max_drawdown.csv', index=False)
print(f"✅ Max Drawdown computed")
print(f"   Worst drawdown: {drawdown_df['max_drawdown_pct'].min():.2f}%")

# ── TASK 5: Fund Scorecard ────────────────────────
print("\n[5/5] Building Fund Scorecard...")
scorecard = perf[['amfi_code','scheme_name','fund_house',
                   'return_3yr_pct','sharpe_ratio',
                   'alpha','expense_ratio_pct','max_drawdown_pct']].copy()

scorecard['return_rank']   = scorecard['return_3yr_pct'].rank(pct=True) * 100
scorecard['sharpe_rank']   = scorecard['sharpe_ratio'].rank(pct=True) * 100
scorecard['alpha_rank']    = scorecard['alpha'].rank(pct=True) * 100
scorecard['expense_rank']  = (1 - scorecard['expense_ratio_pct'].rank(pct=True)) * 100
scorecard['drawdown_rank'] = (1 - scorecard['max_drawdown_pct'].rank(pct=True)) * 100

scorecard['composite_score'] = (
    scorecard['return_rank']   * 0.30 +
    scorecard['sharpe_rank']   * 0.25 +
    scorecard['alpha_rank']    * 0.20 +
    scorecard['expense_rank']  * 0.15 +
    scorecard['drawdown_rank'] * 0.10
).round(2)

scorecard = scorecard.sort_values('composite_score', ascending=False)
scorecard.to_csv(REPORTS_PATH + 'fund_scorecard.csv', index=False)

print("\n--- TOP 5 FUNDS BY COMPOSITE SCORE ---")
print(scorecard[['scheme_name','composite_score','return_3yr_pct','sharpe_ratio']].head(5).to_string())

# ── CHART: Top 10 Funds by Score ─────────────────
top10 = scorecard.head(10)
plt.figure(figsize=(12, 7))
bars = plt.barh(
    [n[:35] for n in top10['scheme_name']],
    top10['composite_score'],
    color='#003f88', edgecolor='white', height=0.6
)
for bar, val in zip(bars, top10['composite_score']):
    plt.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
             f'{val:.1f}', va='center', fontsize=9, fontweight='bold')
plt.title('Top 10 Funds — Composite Performance Score',
          fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Composite Score (0-100)')
plt.grid(True, axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig(REPORTS_PATH + 'chart7_fund_scorecard.png', dpi=150)
plt.close()

# ── CHART: Risk vs Return ─────────────────────────
plt.figure(figsize=(12, 8))
plt.scatter(
    perf['std_dev_ann_pct'],
    perf['return_3yr_pct'],
    s=perf['sharpe_ratio'] * 100,
    c='#e63946', alpha=0.6, edgecolors='white'
)
plt.title('Risk vs Return — All 40 Funds\n(Bubble size = Sharpe Ratio)',
          fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Risk — Standard Deviation (%)')
plt.ylabel('3 Year Return (%)')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(REPORTS_PATH + 'chart8_risk_vs_return.png', dpi=150)
plt.close()

print("\n" + "="*50)
print("DAY 4 COMPLETE! ✅")
print("Files saved:")
print("  ✅ cagr_report.csv")
print("  ✅ sharpe_values.csv")
print("  ✅ max_drawdown.csv")
print("  ✅ fund_scorecard.csv")
print("  ✅ chart7_fund_scorecard.png")
print("  ✅ chart8_risk_vs_return.png")
print("="*50)