
import streamlit as st
import plotly.express as px

from data_cleaning import load_data
from analysis import (
    get_sales_by_category,
    get_sales_by_region,
    get_top_products,
    get_top_customers
)
from database import save_to_database, get_database_info

st.set_page_config(
    page_title="Sales & Revenue Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales & Revenue Analysis Dashboard")
st.write("Interactive analysis of sales, profit, customers and products.")

# Load data
@st.cache_data
def get_data():
    return load_data()

try:
    df = get_data()
    save_to_database(df)

except Exception as error:
    st.error(f"Unable to load data: {error}")
    st.stop()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

years = sorted(df["Year"].dropna().unique())
regions = sorted(df["Region"].dropna().unique())
categories = sorted(df["Category"].dropna().unique())

selected_years = st.sidebar.multiselect(
    "Select Year", years, default=years
)

selected_regions = st.sidebar.multiselect(
    "Select Region", regions, default=regions
)

selected_categories = st.sidebar.multiselect(
    "Select Category", categories, default=categories
)

filtered_df = df[
    df["Year"].isin(selected_years)
    & df["Region"].isin(selected_regions)
    & df["Category"].isin(selected_categories)
]

if filtered_df.empty:
    st.warning("No data available for these filters.")
    st.stop()

# KPI calculations
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer ID"].nunique()
total_quantity = filtered_df["Quantity"].sum()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales != 0 else 0
)

# KPI cards
st.subheader("Business Overview")

c1, c2, c3 = st.columns(3)
c4, c5, c6 = st.columns(3)

c1.metric("Total Sales", f"${total_sales:,.2f}")
c2.metric("Total Profit", f"${total_profit:,.2f}")
c3.metric("Total Orders", f"{total_orders:,}")
c4.metric("Total Customers", f"{total_customers:,}")
c5.metric("Total Quantity", f"{total_quantity:,}")
c6.metric("Profit Margin", f"{profit_margin:.2f}%")

st.divider()

# Monthly sales trend
st.subheader("Monthly Sales Trend")

monthly = (
    filtered_df.groupby("Year Month", as_index=False)
    [["Sales", "Profit"]].sum()
    .sort_values("Year Month")
)

fig_monthly = px.line(
    monthly,
    x="Year Month",
    y=["Sales", "Profit"],
    markers=True,
    title="Monthly Sales and Profit"
)

st.plotly_chart(fig_monthly, use_container_width=True)

# Category and regional analysis
left, right = st.columns(2)

with left:
    category_data = get_sales_by_category(filtered_df)

    fig_category = px.bar(
        category_data,
        x="Category",
        y="Sales",
        color="Category",
        title="Sales by Category"
    )

    st.plotly_chart(fig_category, use_container_width=True)

with right:
    region_data = get_sales_by_region(filtered_df)

    fig_region = px.bar(
        region_data,
        x="Region",
        y="Profit",
        color="Region",
        title="Profit by Region"
    )

    st.plotly_chart(fig_region, use_container_width=True)

# Top products and customers
left, right = st.columns(2)

with left:
    products = get_top_products(filtered_df)

    fig_products = px.bar(
        products,
        x="Sales",
        y="Product Name",
        orientation="h",
        title="Top 5 Products by Sales"
    )

    fig_products.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig_products, use_container_width=True)

with right:
    customers = get_top_customers(filtered_df)

    fig_customers = px.bar(
        customers,
        x="Sales",
        y="Customer Name",
        orientation="h",
        title="Top 5 Customers by Sales"
    )

    fig_customers.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig_customers, use_container_width=True)

# Detailed data
st.subheader("Sales Data")
st.dataframe(filtered_df, use_container_width=True)

# Database information
st.sidebar.divider()
st.sidebar.subheader("Database")
st.sidebar.write(
    f"Records saved: {get_database_info():,}"
)

st.sidebar.success("Dashboard loaded successfully!")
