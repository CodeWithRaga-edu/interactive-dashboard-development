import pandas as pd
import plotly.express as px
import streamlit as st

# Load dataset
data = pd.read_csv("sales_dashboard_data.csv")

# Dashboard title
st.title("Sales Analytics Dashboard")

# Dataset preview
st.subheader("Dataset Preview")
st.write(data)

# KPIs
total_sales = data["Sales"].sum()
total_profit = data["Profit"].sum()
total_orders = data["Orders"].sum()

st.metric("Total Sales", total_sales)
st.metric("Total Profit", total_profit)
st.metric("Total Orders", total_orders)

# Sales trend chart
sales_chart = px.line(
    data,
    x="Month",
    y="Sales",
    color="Region",
    title="Monthly Sales Trend"
)

st.plotly_chart(sales_chart)

# Profit chart
profit_chart = px.bar(
    data,
    x="Month",
    y="Profit",
    color="Region",
    title="Profit Analysis"
)

st.plotly_chart(profit_chart)

# Orders distribution
orders_chart = px.pie(
    data,
    values="Orders",
    names="Region",
    title="Orders Distribution"
)

st.plotly_chart(orders_chart)

# Region filter
region = st.selectbox(
    "Select Region",
    data["Region"].unique()
)

filtered_data = data[data["Region"] == region]

st.write(filtered_data)

# Filtered sales chart
filtered_chart = px.line(
    filtered_data,
    x="Month",
    y="Sales",
    title=f"Sales Trend - {region}"
)

st.plotly_chart(filtered_chart)

# Insights
st.subheader("Business Insights")

st.write("""
- Bangalore generates higher sales.
- Sales increase steadily every month.
- Profit margins are improving.
- Orders are increasing consistently.
""")