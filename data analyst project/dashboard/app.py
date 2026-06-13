import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="E-commerce Analytics", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("data/sales_clean.csv", parse_dates=["order_date"])
    return df

df = load_data()

# --- Sidebar Filters ---
st.sidebar.title("🔍 Filters")
category = st.sidebar.multiselect("Category", df["category"].unique(),
                                   default=df["category"].unique())
region = st.sidebar.multiselect("Region", df["region"].unique(),
                                 default=df["region"].unique())
year = st.sidebar.multiselect("Year", sorted(df["year"].unique()),
                               default=sorted(df["year"].unique()))

filtered = df[
    df["category"].isin(category) &
    df["region"].isin(region) &
    df["year"].isin(year)
]

# --- KPI Cards ---
st.title("🛒 E-commerce Sales Analytics Dashboard")
k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Revenue", f"₹{filtered['revenue'].sum():,.0f}")
k2.metric("Total Orders", f"{filtered['order_id'].nunique():,}")
k3.metric("Avg Order Value", f"₹{filtered['revenue'].mean():,.0f}")
k4.metric("Return Rate", f"{filtered['returned'].mean()*100:.1f}%")

st.divider()

# --- Charts Row 1 ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("Monthly Revenue Trend")
    trend = filtered.resample("ME", on="order_date")["revenue"].sum()
    fig, ax = plt.subplots(figsize=(6, 3))
    ax.plot(trend.index, trend.values, color="#2563EB", linewidth=2)
    ax.fill_between(trend.index, trend.values, alpha=0.1, color="#2563EB")
    ax.set_ylabel("Revenue (₹)")
    plt.tight_layout()
    st.pyplot(fig)

with col2:
    st.subheader("Revenue by Category")
    cat_rev = filtered.groupby("category")["revenue"].sum().sort_values()
    fig, ax = plt.subplots(figsize=(6, 3))
    cat_rev.plot(kind="barh", ax=ax, color="#60A5FA")
    ax.set_xlabel("Revenue (₹)")
    plt.tight_layout()
    st.pyplot(fig)

# --- Charts Row 2 ---
col3, col4 = st.columns(2)

with col3:
    st.subheader("Region vs Category Heatmap")
    pivot = filtered.pivot_table(values="revenue", index="region",
                                  columns="category", aggfunc="sum")
    fig, ax = plt.subplots(figsize=(6, 3))
    sns.heatmap(pivot, annot=True, fmt=".0f", cmap="Blues", ax=ax)
    plt.tight_layout()
    st.pyplot(fig)

with col4:
    st.subheader("Top 10 Customers")
    top_custs = (filtered.groupby("customer_id")["revenue"]
                 .sum().sort_values(ascending=False).head(10))
    st.bar_chart(top_custs)

st.divider()
st.subheader("📋 Raw Data Preview")
st.dataframe(filtered.head(100), use_container_width=True)