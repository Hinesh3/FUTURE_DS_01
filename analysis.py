# -*- coding: utf-8 -*-
"""
=======================================================
  Business Sales Performance Analytics - Task 1
  Future Interns Data Science & Analytics Program 2026
  Author: [Your Name]
  Dataset: India E-Commerce Sales Data 2024-2025
=======================================================
"""

import sys
import io
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from matplotlib.gridspec import GridSpec
import warnings
warnings.filterwarnings('ignore')

# Fix Windows console encoding
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# ─────────────────────────────────────────────
# 1. LOAD & INSPECT DATA
# ─────────────────────────────────────────────
print("=" * 60)
print("  BUSINESS SALES PERFORMANCE ANALYTICS")
print("  India E-Commerce Dataset | 2024-2025")
print("=" * 60)

df = pd.read_csv('sales_data.csv', parse_dates=['Order_Date', 'Ship_Date'])

print(f"\n[+] Dataset Shape : {df.shape[0]} rows x {df.shape[1]} columns")
print(f"\n[+] Columns:\n{list(df.columns)}")
print(f"\n[+] Data Types:\n{df.dtypes}")
print(f"\n[+] Missing Values:\n{df.isnull().sum()}")
print(f"\n[+] Basic Statistics:\n{df[['Sales','Quantity','Discount','Profit']].describe().round(2)}")

# ─────────────────────────────────────────────
# 2. DATA CLEANING & FEATURE ENGINEERING
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("  DATA CLEANING & FEATURE ENGINEERING")
print("=" * 60)

# Extract time features
df['Year']       = df['Order_Date'].dt.year
df['Month']      = df['Order_Date'].dt.month
df['Quarter']    = df['Order_Date'].dt.quarter
df['Month_Name'] = df['Order_Date'].dt.strftime('%b')
df['YearMonth']  = df['Order_Date'].dt.to_period('M')

# Derived KPIs
df['Revenue']       = df['Sales'] * df['Quantity']
df['Net_Revenue']   = df['Revenue'] * (1 - df['Discount'])
df['Profit_Margin'] = (df['Profit'] / df['Net_Revenue'] * 100).round(2)
df['Ship_Days']     = (df['Ship_Date'] - df['Order_Date']).dt.days

print(f"\n[OK] Features engineered: Revenue, Net_Revenue, Profit_Margin, Ship_Days")
print(f"\nTotal Revenue    : Rs {df['Revenue'].sum():,.0f}")
print(f"Total Net Revenue: Rs {df['Net_Revenue'].sum():,.0f}")
print(f"Total Profit     : Rs {df['Profit'].sum():,.0f}")
print(f"Total Orders     : {df['Order_ID'].nunique()}")
print(f"Unique Customers : {df['Customer_ID'].nunique()}")
print(f"Avg Order Value  : Rs {df['Net_Revenue'].mean():,.0f}")

# ─────────────────────────────────────────────
# 3. KPI ANALYSIS
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("  KPI ANALYSIS")
print("=" * 60)

# Revenue by Category
cat_revenue = df.groupby('Category').agg(
    Revenue=('Net_Revenue', 'sum'),
    Profit=('Profit', 'sum'),
    Orders=('Order_ID', 'count')
).sort_values('Revenue', ascending=False)
cat_revenue['Profit_Margin%'] = (cat_revenue['Profit'] / cat_revenue['Revenue'] * 100).round(1)
print(f"\nRevenue by Category:\n{cat_revenue.round(0)}")

# Revenue by Region
reg_revenue = df.groupby('Region').agg(
    Revenue=('Net_Revenue', 'sum'),
    Profit=('Profit', 'sum'),
    Orders=('Order_ID', 'count')
).sort_values('Revenue', ascending=False)
reg_revenue['Profit_Margin%'] = (reg_revenue['Profit'] / reg_revenue['Revenue'] * 100).round(1)
print(f"\nRevenue by Region:\n{reg_revenue.round(0)}")

# Top 10 Products
top_products = df.groupby('Product_Name').agg(
    Revenue=('Net_Revenue', 'sum'),
    Profit=('Profit', 'sum'),
    Units_Sold=('Quantity', 'sum')
).sort_values('Revenue', ascending=False).head(10)
print(f"\nTop 10 Products by Revenue:\n{top_products.round(0)}")

# Revenue by Segment
seg_revenue = df.groupby('Segment').agg(
    Revenue=('Net_Revenue', 'sum'),
    Profit=('Profit', 'sum'),
    Customers=('Customer_ID', 'nunique')
).sort_values('Revenue', ascending=False)
print(f"\nRevenue by Segment:\n{seg_revenue.round(0)}")

# Revenue by Ship Mode
ship_revenue = df.groupby('Ship_Mode').agg(
    Revenue=('Net_Revenue', 'sum'),
    Orders=('Order_ID', 'count'),
    Avg_Ship_Days=('Ship_Days', 'mean')
).sort_values('Revenue', ascending=False)
print(f"\nRevenue by Shipping Mode:\n{ship_revenue.round(2)}")

# Monthly Trend
monthly = df.groupby(['Year', 'Month', 'Month_Name']).agg(
    Revenue=('Net_Revenue', 'sum'),
    Profit=('Profit', 'sum'),
    Orders=('Order_ID', 'count')
).reset_index().sort_values(['Year', 'Month'])
print(f"\nMonthly Revenue Trend:\n{monthly[['Year','Month_Name','Revenue','Profit','Orders']].to_string(index=False)}")

# ─────────────────────────────────────────────
# 4. VISUALIZATIONS
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("  GENERATING VISUALIZATIONS ...")
print("=" * 60)

# Suppress interactive display (save to files only)
plt.switch_backend('Agg')

# Color palette
COLORS = {
    'primary'  : '#6C63FF',
    'secondary': '#FF6B6B',
    'accent'   : '#4ECDC4',
    'gold'     : '#FFD93D',
    'purple'   : '#845EC2',
    'green'    : '#2DD4BF',
    'bg'       : '#0F172A',
    'card'     : '#1E293B',
    'text'     : '#F1F5F9',
    'muted'    : '#94A3B8'
}

CAT_PALETTE = ['#6C63FF', '#FF6B6B', '#4ECDC4', '#FFD93D', '#845EC2']
REGION_PAL  = ['#FF6B6B', '#6C63FF', '#4ECDC4', '#FFD93D', '#2DD4BF']

plt.rcParams.update({
    'figure.facecolor': COLORS['bg'],
    'axes.facecolor'  : COLORS['card'],
    'axes.edgecolor'  : COLORS['muted'],
    'axes.labelcolor' : COLORS['text'],
    'text.color'      : COLORS['text'],
    'xtick.color'     : COLORS['muted'],
    'ytick.color'     : COLORS['muted'],
    'grid.color'      : '#334155',
    'grid.alpha'      : 0.5,
    'font.family'     : 'DejaVu Sans',
})

def fmt_inr(x, pos):
    """Format axis in lakhs"""
    return f'Rs{x/1e5:.0f}L' if x >= 1e5 else f'Rs{x:.0f}'

# ── FIGURE 1: Overview Dashboard ─────────────
fig = plt.figure(figsize=(22, 14), facecolor=COLORS['bg'])
fig.suptitle('India E-Commerce Sales Analytics Dashboard | 2024-2025',
             fontsize=20, fontweight='bold', color=COLORS['text'], y=0.98)

gs = GridSpec(3, 4, figure=fig, hspace=0.45, wspace=0.35)

# 1a. Revenue by Category (Bar)
ax1 = fig.add_subplot(gs[0, :2])
bars = ax1.bar(cat_revenue.index, cat_revenue['Revenue'],
               color=CAT_PALETTE[:len(cat_revenue)], edgecolor='white', linewidth=0.5)
ax1.set_title('Revenue by Category', fontsize=13, fontweight='bold', pad=10)
ax1.set_ylabel('Revenue')
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(fmt_inr))
ax1.grid(axis='y', alpha=0.4)
for bar, val in zip(bars, cat_revenue['Revenue']):
    ax1.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 5000,
             f'Rs{val/1e5:.1f}L', ha='center', va='bottom', fontsize=9,
             fontweight='bold', color=COLORS['text'])

# 1b. Revenue by Region (Horizontal Bar)
ax2 = fig.add_subplot(gs[0, 2:])
h_bars = ax2.barh(reg_revenue.index, reg_revenue['Revenue'],
                  color=REGION_PAL[:len(reg_revenue)], edgecolor='white', linewidth=0.5)
ax2.set_title('Revenue by Region', fontsize=13, fontweight='bold', pad=10)
ax2.set_xlabel('Revenue')
ax2.xaxis.set_major_formatter(mticker.FuncFormatter(fmt_inr))
ax2.grid(axis='x', alpha=0.4)
for bar, val in zip(h_bars, reg_revenue['Revenue']):
    ax2.text(bar.get_width() + 5000, bar.get_y() + bar.get_height()/2.,
             f'Rs{val/1e5:.1f}L', va='center', fontsize=9,
             fontweight='bold', color=COLORS['text'])

# 1c. Monthly Revenue Trend (Line)
ax3 = fig.add_subplot(gs[1, :3])
for year, grp in monthly.groupby('Year'):
    color = COLORS['primary'] if year == 2024 else COLORS['secondary']
    label = str(year)
    ax3.plot(range(len(grp)), grp['Revenue'], marker='o', linewidth=2.5,
             markersize=6, color=color, label=label)
    ax3.fill_between(range(len(grp)), grp['Revenue'], alpha=0.15, color=color)
ax3.set_title('Monthly Revenue Trend', fontsize=13, fontweight='bold', pad=10)
ax3.set_ylabel('Revenue')
ax3.yaxis.set_major_formatter(mticker.FuncFormatter(fmt_inr))
labels_2024 = monthly[monthly['Year'] == 2024]['Month_Name'].tolist()
ax3.set_xticks(range(len(labels_2024)))
ax3.set_xticklabels(labels_2024, rotation=30)
ax3.legend(fontsize=10)
ax3.grid(True, alpha=0.4)

# 1d. Profit Margin by Category (Donut)
ax4 = fig.add_subplot(gs[1, 3])
margins = cat_revenue['Profit_Margin%']
wedges, texts, autotexts = ax4.pie(
    margins, labels=cat_revenue.index, colors=CAT_PALETTE[:len(cat_revenue)],
    autopct='%1.1f%%', startangle=90,
    wedgeprops=dict(width=0.6, edgecolor=COLORS['bg'], linewidth=2),
    textprops={'fontsize': 8, 'color': COLORS['text']}
)
for at in autotexts:
    at.set_fontsize(8)
    at.set_color(COLORS['bg'])
    at.set_fontweight('bold')
ax4.set_title('Profit Margin\nShare by Category', fontsize=11, fontweight='bold', pad=5)

# 1e. Top 10 Products (Horizontal Bar)
ax5 = fig.add_subplot(gs[2, :])
top_p = top_products.reset_index()
colors_grad = plt.cm.plasma(np.linspace(0.2, 0.9, len(top_p)))
h = ax5.barh(top_p['Product_Name'], top_p['Revenue'],
             color=colors_grad, edgecolor='white', linewidth=0.3)
ax5.set_title('Top 10 Products by Revenue', fontsize=13, fontweight='bold', pad=10)
ax5.set_xlabel('Revenue')
ax5.xaxis.set_major_formatter(mticker.FuncFormatter(fmt_inr))
ax5.grid(axis='x', alpha=0.4)
for bar, val in zip(h, top_p['Revenue']):
    ax5.text(bar.get_width() + 2000, bar.get_y() + bar.get_height()/2.,
             f'Rs{val/1e5:.1f}L', va='center', fontsize=9,
             fontweight='bold', color=COLORS['text'])

plt.savefig('dashboard_overview.png', dpi=180, bbox_inches='tight',
            facecolor=COLORS['bg'])
print("[OK] Saved: dashboard_overview.png")

# ── FIGURE 2: Deep-Dive Analysis ─────────────
fig2, axes = plt.subplots(2, 3, figsize=(22, 12), facecolor=COLORS['bg'])
fig2.suptitle('Deep-Dive Sales Analysis | India E-Commerce 2024-2025',
              fontsize=18, fontweight='bold', color=COLORS['text'], y=0.98)

# Sub-Category Revenue
sub_cat = df.groupby('Sub_Category')['Net_Revenue'].sum().sort_values(ascending=False)
axes[0, 0].bar(sub_cat.index, sub_cat.values,
               color=plt.cm.viridis(np.linspace(0.2, 0.9, len(sub_cat))),
               edgecolor='white', linewidth=0.3)
axes[0, 0].set_title('Revenue by Sub-Category', fontweight='bold')
axes[0, 0].set_ylabel('Revenue')
axes[0, 0].yaxis.set_major_formatter(mticker.FuncFormatter(fmt_inr))
axes[0, 0].tick_params(axis='x', rotation=45)
axes[0, 0].grid(axis='y', alpha=0.4)

# Customer Segment (Pie)
seg = df.groupby('Segment')['Net_Revenue'].sum()
axes[0, 1].pie(seg, labels=seg.index,
               colors=[COLORS['primary'], COLORS['secondary'], COLORS['accent']],
               autopct='%1.1f%%', startangle=90,
               wedgeprops=dict(edgecolor=COLORS['bg'], linewidth=2),
               textprops={'fontsize': 10, 'color': COLORS['text']})
axes[0, 1].set_title('Revenue by Customer Segment', fontweight='bold')

# Quarterly Revenue
quarterly = df.groupby(['Year', 'Quarter'])['Net_Revenue'].sum().reset_index()
quarterly['Label'] = quarterly['Year'].astype(str) + ' Q' + quarterly['Quarter'].astype(str)
bar_colors = [COLORS['primary'] if y == 2024 else COLORS['secondary'] for y in quarterly['Year']]
axes[0, 2].bar(quarterly['Label'], quarterly['Net_Revenue'],
               color=bar_colors, edgecolor='white', linewidth=0.3)
axes[0, 2].set_title('Quarterly Revenue Breakdown', fontweight='bold')
axes[0, 2].set_ylabel('Revenue')
axes[0, 2].yaxis.set_major_formatter(mticker.FuncFormatter(fmt_inr))
axes[0, 2].tick_params(axis='x', rotation=30)
axes[0, 2].grid(axis='y', alpha=0.4)

# Profit vs Revenue Scatter
sc = axes[1, 0].scatter(df['Net_Revenue'], df['Profit'],
                   c=df['Discount'], cmap='plasma', alpha=0.7, s=50,
                   edgecolors='white', linewidth=0.3)
axes[1, 0].set_title('Profit vs. Revenue\n(Color = Discount %)', fontweight='bold')
axes[1, 0].set_xlabel('Net Revenue')
axes[1, 0].set_ylabel('Profit')
axes[1, 0].xaxis.set_major_formatter(mticker.FuncFormatter(fmt_inr))
axes[1, 0].yaxis.set_major_formatter(mticker.FuncFormatter(fmt_inr))
axes[1, 0].grid(True, alpha=0.4)

# Top States by Revenue
top_states = df.groupby('State')['Net_Revenue'].sum().sort_values(ascending=False).head(10)
axes[1, 1].barh(top_states.index, top_states.values,
                color=plt.cm.coolwarm(np.linspace(0.1, 0.9, 10)),
                edgecolor='white', linewidth=0.3)
axes[1, 1].set_title('Top 10 States by Revenue', fontweight='bold')
axes[1, 1].set_xlabel('Revenue')
axes[1, 1].xaxis.set_major_formatter(mticker.FuncFormatter(fmt_inr))
axes[1, 1].grid(axis='x', alpha=0.4)

# Discount Impact on Profit Margin
disc_bins = pd.cut(df['Discount'], bins=[-0.01, 0, 0.05, 0.10, 0.15, 1.0],
                   labels=['0%', '1-5%', '6-10%', '11-15%', '>15%'])
disc_analysis = df.groupby(disc_bins, observed=True)['Profit_Margin'].mean()
axes[1, 2].bar(disc_analysis.index, disc_analysis.values,
               color=[COLORS['green'], COLORS['accent'], COLORS['gold'],
                      COLORS['secondary'], COLORS['purple']],
               edgecolor='white', linewidth=0.3)
axes[1, 2].set_title('Avg Profit Margin by\nDiscount Band', fontweight='bold')
axes[1, 2].set_xlabel('Discount Level')
axes[1, 2].set_ylabel('Avg Profit Margin (%)')
axes[1, 2].grid(axis='y', alpha=0.4)
for bar, val in zip(axes[1, 2].patches, disc_analysis.values):
    axes[1, 2].text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.3,
                    f'{val:.1f}%', ha='center', va='bottom', fontsize=9, fontweight='bold')

for ax in axes.flat:
    ax.set_facecolor(COLORS['card'])

plt.savefig('dashboard_deepdive.png', dpi=180, bbox_inches='tight',
            facecolor=COLORS['bg'])
print("[OK] Saved: dashboard_deepdive.png")

# ─────────────────────────────────────────────
# 5. BUSINESS INSIGHTS & RECOMMENDATIONS
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("  KEY BUSINESS INSIGHTS & RECOMMENDATIONS")
print("=" * 60)

total_rev    = df['Net_Revenue'].sum()
total_profit = df['Profit'].sum()
overall_margin = (total_profit / total_rev * 100)

best_cat     = cat_revenue['Revenue'].idxmax()
best_region  = reg_revenue['Revenue'].idxmax()
best_product = top_products.index[0]
best_state   = top_states.index[0]

print(f"""
EXECUTIVE SUMMARY
---------------------------------------------------------
  Total Net Revenue : Rs {total_rev:>12,.0f}
  Total Profit      : Rs {total_profit:>12,.0f}
  Overall Margin    : {overall_margin:>8.1f}%
  Total Orders      : {df['Order_ID'].nunique():>12,}
  Unique Customers  : {df['Customer_ID'].nunique():>12,}
---------------------------------------------------------

INSIGHT 1 - Top Revenue Driver
  >> '{best_cat}' is the #1 revenue category.
  >> Recommendation: Expand Phones & Laptops product lines.

INSIGHT 2 - Regional Performance
  >> '{best_region}' region generates highest revenue.
  >> Recommendation: Replicate South strategy in Central & East.

INSIGHT 3 - Star Product
  >> '{best_product}' is the best-selling product.
  >> Recommendation: Bundle with accessories; loyalty rewards.

INSIGHT 4 - Discount Impact
  >> Heavy discounting (>10%) reduces profit margins.
  >> Recommendation: Cap discounts at 5-10%.

INSIGHT 5 - State Opportunity
  >> '{best_state}' leads all states in revenue.
  >> Recommendation: Expand logistics to underserved states.

INSIGHT 6 - Customer Segment
  >> Corporate segment has highest average order value.
  >> Recommendation: Launch B2B loyalty program.

INSIGHT 7 - Shipping Optimization
  >> First Class shipping correlates with higher AOV.
  >> Recommendation: Incentivize premium shipping for orders >Rs50,000.
""")

print("=" * 60)
print("  Analysis Complete! Check dashboard_overview.png and dashboard_deepdive.png")
print("=" * 60)
