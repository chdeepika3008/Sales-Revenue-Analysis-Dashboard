import streamlit as st
import pandas as pd
import plotly.express as px

# page configuration #
st.set_page_config(
    page_title="Sales & Revenue Dashboard",
    layout="wide"
)

# load data #
@st.cache_data
def load_data():
    df = pd.read_csv("sales_data.csv")
    return df

df = load_data()

# title #
st.title(" Sales & Revenue Analysis Dashboard")
st.markdown("Analyze sales performance, profits, regions, and top-performing products.")


# sidebar filters #

st.sidebar.header(" Filters")

region_filter = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

category_filter = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

segment_filter = st.sidebar.multiselect(
    "Select Segment",
    options=df["Segment"].unique(),
    default=df["Segment"].unique()
)

# Apply filters
filtered_df = df[
    (df["Region"].isin(region_filter)) &
    (df["Category"].isin(category_filter)) &
    (df["Segment"].isin(segment_filter))
]


# KPI section

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_quantity = filtered_df["Quantity"].sum()
avg_sales = filtered_df["Sales"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric(" Total Sales", f"${total_sales:,.0f}")
col2.metric(" Total Profit", f"${total_profit:,.0f}")
col3.metric(" Quantity Sold", f"{total_quantity:,}")
col4.metric(" Avg Sale", f"${avg_sales:,.0f}")

st.markdown("---")

# sales by region #

col1, col2 = st.columns(2)

with col1:
    region_sales = (
        filtered_df.groupby("Region")["Sales"]
        .sum()
        .reset_index()
    )

    fig_region = px.pie(
        region_sales,
        names="Region",
        values="Sales",
        title="Sales by Region"
    )

    st.plotly_chart(fig_region, use_container_width=True)

# sales by category #

with col2:
    category_sales = (
        filtered_df.groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )

    fig_category = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        title="Sales by Category"
    )

    st.plotly_chart(fig_category, use_container_width=True)

# top products #

top_products = (
    filtered_df.groupby("Sub-Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig_products = px.bar(
    top_products,
    x="Sub-Category",
    y="Sales",
    title="Top 10 Products by Sales",
    color="Sales"
)

st.plotly_chart(fig_products, use_container_width=True)


# profit by category #

profit_category = (
    filtered_df.groupby("Category")["Profit"]
    .sum()
    .reset_index()
)

fig_profit = px.bar(
    profit_category,
    x="Category",
    y="Profit",
    title="Profit by Category",
    color="Profit"
)

st.plotly_chart(fig_profit, use_container_width=True)

# sales by state #
state_sales = (
    filtered_df.groupby("State")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig_state = px.bar(
    state_sales,
    x="State",
    y="Sales",
    title="Top 10 States by Sales",
    color="Sales"
)

st.plotly_chart(fig_state, use_container_width=True)

# business insights #
st.subheader(" Business Insights")

highest_region = region_sales.sort_values(
    by="Sales",
    ascending=False
).iloc[0]["Region"]

highest_product = top_products.iloc[0]["Sub-Category"]

highest_category = category_sales.sort_values(
    by="Sales",
    ascending=False
).iloc[0]["Category"]

st.success(f"Highest Revenue Region: {highest_region}")
st.success(f"Best Selling Product: {highest_product}")
st.success(f"Top Category: {highest_category}")

# data preview #
with st.expander("View Dataset"):
    st.dataframe(filtered_df)

# footer #
st.markdown("---")
st.caption("Built with Python, Pandas, Plotly, and Streamlit")