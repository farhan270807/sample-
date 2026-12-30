from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "orders.csv"

def load_data(path=DATA_PATH):
    df = pd.read_csv(path, parse_dates=["order_date"])
    df["returned"] = df["returned"].astype(bool)
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    return df

def calculate_kpis(df):
    total_orders = len(df)
    net_revenue = df["revenue"].sum()
    return {
        "orders": int(total_orders),
        "net_revenue": float(net_revenue),
        "customers": int(df["customer_id"].nunique()),
        "return_rate": float(df["returned"].mean() * 100),
        "average_order_value": float(net_revenue / total_orders) if total_orders else 0.0,
    }

def category_summary(df):
    return (df.groupby("category", as_index=False)
            .agg(net_revenue=("revenue", "sum"),
                 orders=("order_id", "count"),
                 return_rate=("returned", "mean"))
            .sort_values("net_revenue", ascending=False))

def monthly_summary(df):
    return (df.groupby("month", as_index=False)
            .agg(net_revenue=("revenue", "sum"), orders=("order_id", "count"))
            .sort_values("month"))

def city_summary(df):
    return (df.groupby("city", as_index=False)
            .agg(net_revenue=("revenue", "sum"), orders=("order_id", "count"))
            .sort_values("net_revenue", ascending=False))
