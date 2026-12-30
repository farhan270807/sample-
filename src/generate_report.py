from pathlib import Path
import matplotlib.pyplot as plt
from analysis import load_data, calculate_kpis, category_summary, monthly_summary

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "reports" / "charts"
OUT.mkdir(parents=True, exist_ok=True)
df = load_data()
k = calculate_kpis(df)
cat = category_summary(df)
monthly = monthly_summary(df)

fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(cat["category"], cat["net_revenue"])
ax.set_title("Net Revenue by Category")
ax.set_ylabel("Net revenue (INR)")
ax.tick_params(axis="x", rotation=20)
fig.tight_layout()
fig.savefig(OUT / "revenue_by_category.png", dpi=160)
plt.close(fig)

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(monthly["month"], monthly["net_revenue"], marker="o")
ax.set_title("Monthly Net Revenue")
ax.set_ylabel("Net revenue (INR)")
ax.tick_params(axis="x", rotation=70)
fig.tight_layout()
fig.savefig(OUT / "monthly_revenue.png", dpi=160)
plt.close(fig)

summary = [
    "CUSTOMER SHOPPING ANALYTICS — SUMMARY",
    f"Orders: {k['orders']:,}",
    f"Unique customers: {k['customers']:,}",
    f"Net revenue: INR {k['net_revenue']:,.2f}",
    f"Return rate: {k['return_rate']:.2f}%",
    f"Average order value: INR {k['average_order_value']:,.2f}",
    f"Top revenue category: {cat.iloc[0]['category']}",
    "",
    "Dataset is synthetic and intended for portfolio learning."
]
(ROOT / "reports" / "summary.txt").write_text("\n".join(summary), encoding="utf-8")
print("\n".join(summary))
