import streamlit as st
import plotly.express as px
from src.analysis import load_data, calculate_kpis, category_summary, monthly_summary, city_summary

st.set_page_config(page_title="Customer Shopping Analytics", page_icon="📊", layout="wide")
st.title("📊 Customer Shopping Behavior & Revenue Analytics")
st.caption("Portfolio project • Python + SQL + Streamlit • Synthetic learning dataset")

df = load_data()
with st.sidebar:
    st.header("Dashboard filters")
    categories = st.multiselect("Product category", sorted(df["category"].unique()), default=sorted(df["category"].unique()))
    cities = st.multiselect("City", sorted(df["city"].unique()), default=sorted(df["city"].unique()))
    channels = st.multiselect("Sales channel", sorted(df["channel"].unique()), default=sorted(df["channel"].unique()))
    start_date, end_date = st.date_input("Order date range", value=(df.order_date.min().date(), df.order_date.max().date()))

filtered = df[
    df.category.isin(categories) & df.city.isin(cities) & df.channel.isin(channels)
    & (df.order_date.dt.date >= start_date) & (df.order_date.dt.date <= end_date)
]
if filtered.empty:
    st.warning("No orders match the selected filters. Adjust the filters.")
    st.stop()

k = calculate_kpis(filtered)
a,b,c,d,e = st.columns(5)
a.metric("Net revenue", f"₹{k['net_revenue']:,.0f}")
b.metric("Orders", f"{k['orders']:,}")
c.metric("Customers", f"{k['customers']:,}")
d.metric("Return rate", f"{k['return_rate']:.1f}%")
e.metric("Average order value", f"₹{k['average_order_value']:,.0f}")

left, right = st.columns(2)
with left:
    st.subheader("Monthly net revenue")
    monthly = monthly_summary(filtered)
    st.plotly_chart(px.line(monthly, x="month", y="net_revenue", markers=True, title="Revenue by month"), use_container_width=True)
with right:
    st.subheader("Revenue by category")
    cat = category_summary(filtered)
    st.plotly_chart(px.bar(cat, x="category", y="net_revenue", color="category", title="Category contribution"), use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Top cities")
    city = city_summary(filtered).head(10)
    st.plotly_chart(px.bar(city, x="city", y="net_revenue", title="Net revenue by city"), use_container_width=True)
with right:
    st.subheader("Sales channel mix")
    channel = filtered.groupby("channel", as_index=False).agg(orders=("order_id","count"))
    st.plotly_chart(px.pie(channel, names="channel", values="orders", hole=.45, title="Orders by channel"), use_container_width=True)

st.subheader("Category performance")
display = cat.copy()
display["return_rate"] = (display["return_rate"] * 100).round(1).astype(str) + "%"
st.dataframe(display, use_container_width=True, hide_index=True)

st.subheader("Filtered order data")
st.dataframe(filtered, use_container_width=True, hide_index=True)
st.download_button("Download filtered data as CSV", filtered.to_csv(index=False).encode("utf-8"), "filtered_orders.csv", "text/csv")
