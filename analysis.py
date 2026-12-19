"""Clean retail data, calculate business KPIs, run SQL and export charts."""
from pathlib import Path
import sqlite3
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)

raw = pd.read_csv(ROOT / "data" / "sales.csv")
sales = raw.drop_duplicates().copy()
duplicates = len(raw) - len(sales)
sales["date"] = pd.to_datetime(sales["date"], errors="coerce")
for col in ["quantity", "unit_price", "unit_cost", "discount"]:
    sales[col] = pd.to_numeric(sales[col], errors="coerce")
# Drop incomplete or invalid orders; report the number removed.
before = len(sales)
sales = sales.dropna()
sales = sales[
    (sales["quantity"] > 0)
    & (sales["unit_price"] > 0)
    & (sales["unit_cost"] >= 0)
    & sales["discount"].between(0, 1)
].copy()
invalid = before - len(sales)
if sales.empty or not sales["order_id"].is_unique:
    raise ValueError("No valid orders or duplicate order IDs")

sales["revenue"] = (sales["quantity"] * sales["unit_price"] * (1 - sales["discount"])).round(2)
sales["profit"] = (sales["revenue"] - sales["quantity"] * sales["unit_cost"]).round(2)
sales["date"] = sales["date"].dt.strftime("%Y-%m-%d")
sales.to_csv(OUT / "cleaned_sales.csv", index=False)

# SQLite is included with Python; no database server required.
with sqlite3.connect(OUT / "retail.db") as conn:
    sales.to_sql("sales", conn, index=False, if_exists="replace")
    statements = (ROOT / "queries.sql").read_text().split(";")
    names = ["kpis", "monthly", "categories", "regions", "products", "customers", "discounts"]
    tables = {}
    for name, query in zip(names, [s for s in statements if s.strip()]):
        tables[name] = pd.read_sql_query(query, conn)
        tables[name].to_csv(OUT / f"{name}.csv", index=False)

k = tables["kpis"].iloc[0]
assert abs(sales.revenue.sum() - k.revenue) < 0.01
assert abs(sales.profit.sum() - k.profit) < 0.01
assert len(sales) == len(raw) - duplicates - invalid

# A compact static dashboard that can be viewed directly on GitHub.
fig, axes = plt.subplots(2, 2, figsize=(12, 8.2), facecolor="white")
fig.subplots_adjust(top=.77, bottom=.12, hspace=.48, wspace=.35)
fig.suptitle("Retail Sales & Business Performance", fontsize=23, x=.08, ha="left", y=.965, fontweight="bold", color="#183247")
fig.text(.08, .915, "Synthetic retail orders | Jan–Nov 2026 | Amounts in INR", color="#637181", fontsize=11)
fig.text(.08, .85, f"Revenue: INR {k.revenue:,.0f}     Profit: INR {k.profit:,.0f}     Orders: {int(k.orders)}     Margin: {k.margin_pct:.1f}%", fontsize=12, color="#183247", fontweight="bold")
monthly = tables["monthly"]
categories = tables["categories"]
regions = tables["regions"]
products = tables["products"].sort_values("profit")
axes[0,0].plot(monthly.month, monthly.revenue, marker="o", color="#147d82", linewidth=2)
axes[0,0].tick_params(axis="x", rotation=45, labelsize=8)
axes[0,0].set_title("Monthly revenue")
positions = range(len(categories))
axes[0,1].bar([x - .18 for x in positions], categories.revenue, width=.36, color="#147d82", label="Revenue")
axes[0,1].bar([x + .18 for x in positions], categories.profit, width=.36, color="#aeced1", label="Profit")
axes[0,1].set_xticks(list(positions), categories.category)
axes[0,1].set_title("Category performance")
axes[0,1].legend(frameon=False)
axes[1,0].bar(regions.region, regions.revenue, color="#507ca5")
axes[1,0].set_title("Revenue by region")
axes[1,1].barh(products["product"], products.profit, color="#147d82")
axes[1,1].set_title("Profit by product")
for i, ax in enumerate(axes.flat):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#d7dfe4")
    ax.set_axisbelow(True)
    axis = ax.xaxis if i == 3 else ax.yaxis
    axis.set_major_formatter(FuncFormatter(lambda value, _: f"{value/1000:,.0f}k"))
    ax.grid(axis="x" if i == 3 else "y", alpha=.18)
    ax.title.set_color("#183247")
fig.text(.08,.025,"Revenue = quantity × selling price after discount. Profit excludes overhead, taxes and delivery costs.",fontsize=9,color="#637181")
fig.savefig(OUT / "dashboard.png", dpi=160, bbox_inches="tight")
plt.close(fig)

top = categories.iloc[0]
best = products.iloc[-1]
region = regions.iloc[0]
month = monthly.loc[monthly.revenue.idxmax()]
customers = tables["customers"].iloc[0]
discounts = tables["discounts"]
report = f"""# Analysis findings

All figures are derived from synthetic sample data, not a real company's results.

## Data quality
- Raw rows: {len(raw)}; duplicate rows removed: {duplicates}; incomplete/invalid rows removed: {invalid}.
- Valid orders: {len(sales)}.

## KPIs
- Revenue: INR {k.revenue:,.2f}
- Gross profit (before overhead): INR {k.profit:,.2f}
- Gross margin: {k.margin_pct:.2f}%
- Average order value: INR {k.revenue/k.orders:,.2f}
- Repeat customer rate: {100*customers.repeat_customers/customers.customers:.2f}%

## Findings and possible actions
1. {top.category} has the highest revenue (INR {top.revenue:,.2f}). Examine demand and inventory before increasing stock.
2. {best['product']} generated the largest gross profit (INR {best.profit:,.2f}). Consider testing product placement or cross-selling.
3. {region.region} has the highest regional revenue (INR {region.revenue:,.2f}). Investigate the underlying order mix before allocating marketing budget.
4. {month.month} recorded the highest monthly revenue (INR {month.revenue:,.2f}). Observe more periods before inferring seasonality.
5. Orders with no discount have a {discounts.iloc[0].margin_pct:.2f}% aggregate margin; orders with a {discounts.iloc[-1].discount:.0%} discount have a {discounts.iloc[-1].margin_pct:.2f}% margin. Compare like-for-like products and test offers before changing prices.

## Limitations
The dataset is simulated; each row represents one order with one product.
Profit excludes overhead, tax, delivery and returns. These findings demonstrate analytical methods, not validated business outcomes.
"""
(OUT / "findings.md").write_text(report, encoding="utf-8")
print(report)
