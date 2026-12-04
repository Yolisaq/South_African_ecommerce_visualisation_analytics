# SOUTH AFRICAN E-COMMERCE SALES ANALYTICS
# 12-CHART DATA VISUALISATION DASHBOARD
# Run in VS Code terminal: python ecommerce_visualisation.py

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from matplotlib.ticker import FuncFormatter

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "south_african_ecommerce_analytics.csv"
OUTPUT_FILE = BASE_DIR / "ecommerce_analytics_dashboard.png"

# 1. LOAD DATA
print("\\nLoading dataset...")
if not DATA_FILE.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

df = pd.read_csv(DATA_FILE, parse_dates=["Order_Date"])
df = df.drop_duplicates(subset=["Order_ID"]).dropna().copy()

numeric_cols = ["Quantity", "Unit_Price_ZAR", "Discount_Rate",
                "Shipping_ZAR", "Revenue_ZAR", "Estimated_Cost_ZAR",
                "Estimated_Profit_ZAR"]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df = df.dropna(subset=numeric_cols)

df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
df["Day_Name"] = df["Order_Date"].dt.day_name()
df["Quarter"] = df["Order_Date"].dt.to_period("Q").astype(str)

# 2. ANALYSE DATA
monthly = df.groupby("Month").agg(
    Revenue=("Revenue_ZAR","sum"),
    Profit=("Estimated_Profit_ZAR","sum")
)
province = df.groupby("Province")["Revenue_ZAR"].sum().sort_values()
category = df.groupby("Category")["Revenue_ZAR"].sum().sort_values(ascending=False)
products = df.groupby("Product")["Quantity"].sum().sort_values().tail(10)
channels = df.groupby("Sales_Channel")["Revenue_ZAR"].sum().sort_values(ascending=False)
payments = df["Payment_Method"].value_counts()
customers = df.groupby("Customer_Type")["Revenue_ZAR"].sum()
weekdays = df["Day_Name"].value_counts().reindex(
    ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
)
quarters = df.groupby("Quarter")["Revenue_ZAR"].sum()
discount_profit = df.groupby("Discount_Rate")["Estimated_Profit_ZAR"].mean().sort_index()

def zar(x, pos):
    return f"R{x:,.0f}"

# 3. CREATE 12 CHARTS
plt.rcParams["font.family"] = "DejaVu Sans"
fig, axes = plt.subplots(3, 4, figsize=(23, 16))
fig.suptitle("SOUTH AFRICAN E-COMMERCE SALES ANALYTICS | 2025",
             fontsize=21, fontweight="bold", y=0.995)
fig.subplots_adjust(left=.06, right=.98, top=.94, bottom=.08,
                    hspace=.52, wspace=.42)

# Chart 1: Monthly revenue
ax=axes[0,0]
ax.plot(monthly.index, monthly["Revenue"], marker="o", linewidth=2)
ax.set_title("1. Monthly Revenue Trend", fontweight="bold")
ax.set_xlabel("Month"); ax.set_ylabel("Revenue (ZAR)")
ax.tick_params(axis="x", rotation=45)
ax.yaxis.set_major_formatter(FuncFormatter(zar)); ax.grid(axis="y", alpha=.3)

# Chart 2: Revenue by province
ax=axes[0,1]
ax.barh(province.index, province.values)
ax.set_title("2. Revenue by Province", fontweight="bold")
ax.set_xlabel("Revenue (ZAR)")
ax.xaxis.set_major_formatter(FuncFormatter(zar)); ax.grid(axis="x", alpha=.3)

# Chart 3: Revenue by category
ax=axes[0,2]
ax.bar(category.index, category.values)
ax.set_title("3. Revenue by Category", fontweight="bold")
ax.set_ylabel("Revenue (ZAR)")
ax.tick_params(axis="x", rotation=35)
ax.yaxis.set_major_formatter(FuncFormatter(zar)); ax.grid(axis="y", alpha=.3)

# Chart 4: Top 10 products
ax=axes[0,3]
ax.barh(products.index, products.values)
ax.set_title("4. Top 10 Products by Units Sold", fontweight="bold")
ax.set_xlabel("Units Sold"); ax.grid(axis="x", alpha=.3)

# Chart 5: Channel share
ax=axes[1,0]
ax.pie(channels.values, labels=channels.index, autopct="%1.1f%%", startangle=90)
ax.set_title("5. Revenue Share by Channel", fontweight="bold")

# Chart 6: Payment methods
ax=axes[1,1]
ax.bar(payments.index, payments.values)
ax.set_title("6. Orders by Payment Method", fontweight="bold")
ax.set_ylabel("Orders"); ax.tick_params(axis="x", rotation=35)
ax.grid(axis="y", alpha=.3)

# Chart 7: Customer type
ax=axes[1,2]
ax.bar(customers.index, customers.values)
ax.set_title("7. Revenue by Customer Type", fontweight="bold")
ax.set_ylabel("Revenue (ZAR)")
ax.yaxis.set_major_formatter(FuncFormatter(zar)); ax.grid(axis="y", alpha=.3)

# Chart 8: Orders by weekday
ax=axes[1,3]
ax.bar(weekdays.index, weekdays.values)
ax.set_title("8. Orders by Day of Week", fontweight="bold")
ax.set_ylabel("Orders"); ax.tick_params(axis="x", rotation=40)
ax.grid(axis="y", alpha=.3)

# Chart 9: Monthly estimated profit
ax=axes[2,0]
ax.plot(monthly.index, monthly["Profit"], marker="s", linewidth=2)
ax.set_title("9. Monthly Estimated Profit", fontweight="bold")
ax.set_xlabel("Month"); ax.set_ylabel("Profit (ZAR)")
ax.tick_params(axis="x", rotation=45)
ax.yaxis.set_major_formatter(FuncFormatter(zar)); ax.grid(axis="y", alpha=.3)

# Chart 10: Quarterly revenue
ax=axes[2,1]
ax.bar(quarters.index, quarters.values)
ax.set_title("10. Revenue by Quarter", fontweight="bold")
ax.set_ylabel("Revenue (ZAR)")
ax.yaxis.set_major_formatter(FuncFormatter(zar)); ax.grid(axis="y", alpha=.3)

# Chart 11: Discount vs average profit
ax=axes[2,2]
ax.plot([f"{x:.0%}" for x in discount_profit.index],
        discount_profit.values, marker="o", linewidth=2)
ax.set_title("11. Discount Rate vs Average Profit", fontweight="bold")
ax.set_xlabel("Discount Rate"); ax.set_ylabel("Average Profit (ZAR)")
ax.yaxis.set_major_formatter(FuncFormatter(zar)); ax.grid(axis="y", alpha=.3)

# Chart 12: Order revenue distribution
ax=axes[2,3]
ax.hist(df["Revenue_ZAR"], bins=18, edgecolor="black")
ax.set_title("12. Order Revenue Distribution", fontweight="bold")
ax.set_xlabel("Order Revenue (ZAR)"); ax.set_ylabel("Frequency")
ax.xaxis.set_major_formatter(FuncFormatter(zar)); ax.grid(axis="y", alpha=.3)

# 4. SAVE AND DISPLAY
fig.savefig(OUTPUT_FILE, dpi=220, bbox_inches="tight")
print(f"Dashboard saved to: {OUTPUT_FILE}")
print("Displaying dashboard. Close the chart window to continue.")
plt.show()

# 5. BUSINESS SUMMARY
revenue_total=df["Revenue_ZAR"].sum()
profit_total=df["Estimated_Profit_ZAR"].sum()
orders=df["Order_ID"].nunique()
units=df["Quantity"].sum()
print("\\n"+"="*55)
print("       E-COMMERCE BUSINESS SUMMARY")
print("="*55)
print(f"Orders analysed:          {orders:,}")
print(f"Units sold:               {units:,}")
print(f"Total revenue:            R{revenue_total:,.2f}")
print(f"Estimated profit:         R{profit_total:,.2f}")
print(f"Average order value:      R{revenue_total/orders:,.2f}")
print(f"Top province:             {province.idxmax()}")
print(f"Top category:             {category.idxmax()}")
print(f"Leading sales channel:    {channels.idxmax()}")
print("="*55)
print("VISUALISATION PROJECT COMPLETED!")
