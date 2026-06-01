import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.patches import FancyBboxPatch
import warnings
warnings.filterwarnings('ignore')

def load_data(filepath):
    df = pd.read_csv(filepath)
    return df

def get_summary(df):
    total_revenue = df['Revenue'].sum()
    total_expenses = df['Expenses'].sum()
    total_profit = df['Profit'].sum()
    profit_margin = (total_profit / total_revenue) * 100
    return total_revenue, total_expenses, total_profit, profit_margin

def monthly_totals(df):
    months = ['January','February','March','April','May','June',
              'July','August','September','October','November','December']
    monthly = df.groupby('Month')[['Revenue','Expenses','Profit']].sum()
    monthly = monthly.reindex(months)
    return monthly

def dept_summary(df):
    return df.groupby('Department')[['Revenue','Expenses','Profit']].sum()

def top_month(df):
    monthly = monthly_totals(df)
    best = monthly['Profit'].idxmax()
    return best, monthly.loc[best, 'Profit']

def create_dashboard(df):
    total_rev, total_exp, total_profit, margin = get_summary(df)
    monthly = monthly_totals(df)
    dept = dept_summary(df)

    fig = plt.figure(figsize=(18, 12), facecolor="#F4F6FB")
    fig.suptitle("Financial Performance Dashboard - FY 2024",
                 fontsize=22, fontweight='bold', color="#1B3A6B", y=0.97)

    gs = gridspec.GridSpec(3, 4, figure=fig, hspace=0.55, wspace=0.4,
                           top=0.91, bottom=0.06, left=0.05, right=0.97)

    kpis = [
        ("Total Revenue", f"Rs.{total_rev/1e6:.2f}M", "#2E75B6"),
        ("Total Expenses", f"Rs.{total_exp/1e6:.2f}M", "#E74C3C"),
        ("Net Profit", f"Rs.{total_profit/1e6:.2f}M", "#27AE60"),
        ("Profit Margin", f"{margin:.1f}%", "#F39C12"),
    ]
    for i, (label, value, color) in enumerate(kpis):
        ax = fig.add_subplot(gs[0, i])
        ax.set_facecolor("white")
        ax.set_xlim(0, 1); ax.set_ylim(0, 1)
        ax.axis('off')
        ax.text(0.5, 0.68, value, ha='center', va='center',
        fontsize=20, fontweight='bold', color=color)
        ax.text(0.5, 0.30, label, ha='center', va='center',
                fontsize=10, color="#1B3A6B")

    months_short = ['Jan','Feb','Mar','Apr','May','Jun',
                    'Jul','Aug','Sep','Oct','Nov','Dec']
    x = range(len(months_short))

    ax1 = fig.add_subplot(gs[1, 0:2])
    ax1.set_facecolor("white")
    ax1.bar([i-0.2 for i in x], monthly['Revenue'], width=0.4,
            label='Revenue', color="#2E75B6", alpha=0.85)
    ax1.bar([i+0.2 for i in x], monthly['Expenses'], width=0.4,
            label='Expenses', color="#E74C3C", alpha=0.85)
    ax1.set_xticks(list(x)); ax1.set_xticklabels(months_short, fontsize=8)
    ax1.set_title("Monthly Revenue vs Expenses", fontweight='bold', color="#1B3A6B")
    ax1.legend(fontsize=8); ax1.grid(axis='y', alpha=0.3)

    ax2 = fig.add_subplot(gs[1, 2:4])
    ax2.set_facecolor("white")
    ax2.plot(months_short, monthly['Profit'], color="#27AE60",
             linewidth=2.5, marker='o', markersize=5)
    ax2.fill_between(months_short, monthly['Profit'], alpha=0.15, color="#27AE60")
    ax2.set_title("Monthly Profit Trend", fontweight='bold', color="#1B3A6B")
    ax2.grid(alpha=0.3)

    ax3 = fig.add_subplot(gs[2, 0:2])
    ax3.pie(dept['Revenue'], labels=dept.index, autopct='%1.1f%%',
            colors=["#2E75B6","#F39C12","#27AE60"], startangle=140)
    ax3.set_title("Revenue by Department", fontweight='bold', color="#1B3A6B")

    ax4 = fig.add_subplot(gs[2, 2:4])
    ax4.set_facecolor("white")
    bars = ax4.bar(dept.index, dept['Profit'],
                   color=["#2E75B6","#F39C12","#27AE60"], alpha=0.85, width=0.5)
    for bar, val in zip(bars, dept['Profit']):
        ax4.text(bar.get_x()+bar.get_width()/2, bar.get_height()+5000,
                 f"Rs.{val/1000:.0f}K", ha='center', fontsize=9,
                 fontweight='bold', color="#1B3A6B")
    ax4.set_title("Net Profit by Department", fontweight='bold', color="#1B3A6B")
    ax4.grid(axis='y', alpha=0.3)

    plt.savefig("financial_dashboard.png", dpi=150, bbox_inches='tight')
    print("Dashboard saved as financial_dashboard.png")
    plt.show()

if __name__ == "__main__":
    df = load_data("financial_data.csv")
    total_rev, total_exp, total_profit, margin = get_summary(df)
    print(f"Total Revenue: Rs.{total_rev:,.0f}")
    print(f"Total Expenses: Rs.{total_exp:,.0f}")
    print(f"Net Profit: Rs.{total_profit:,.0f}")
    print(f"Profit Margin: {margin:.1f}%")
    create_dashboard(df)
    print("Project Complete!")