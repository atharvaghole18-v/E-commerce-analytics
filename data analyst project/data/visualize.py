import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid", palette="muted")

def load_data():
    return pd.read_csv("data/sales_clean.csv", parse_dates=["order_date"])

def plot_revenue_by_category(df):
    data = df.groupby("category")["revenue"].sum().sort_values()
    fig, ax = plt.subplots(figsize=(8, 4))
    data.plot(kind="barh", ax=ax, color=sns.color_palette("Blues_r", len(data)))
    ax.set_title("Revenue by Category")
    ax.set_xlabel("Total Revenue (₹)")
    plt.tight_layout()
    plt.savefig("charts/revenue_by_category.png", dpi=150)
    plt.show()

def plot_monthly_trend(df):
    trend = df.groupby("order_date").resample("M", on="order_date")["revenue"].sum()
    fig, ax = plt.subplots(figsize=(10, 4))
    trend.plot(ax=ax, color="#2563EB", linewidth=2)
    ax.fill_between(trend.index, trend.values, alpha=0.1, color="#2563EB")
    ax.set_title("Monthly Revenue Trend")
    ax.set_ylabel("Revenue (₹)")
    plt.tight_layout()
    plt.savefig("charts/monthly_trend.png", dpi=150)
    plt.show()

def plot_region_heatmap(df):
    pivot = df.pivot_table(values="revenue", index="region",
                           columns="category", aggfunc="sum")
    fig, ax = plt.subplots(figsize=(9, 4))
    sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlOrRd", ax=ax)
    ax.set_title("Revenue Heatmap: Region × Category")
    plt.tight_layout()
    plt.savefig("charts/heatmap.png", dpi=150)
    plt.show()

def plot_payment_distribution(df):
    counts = df["payment_method"].value_counts()
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(counts, labels=counts.index, autopct="%1.1f%%",
           colors=sns.color_palette("pastel"))
    ax.set_title("Payment Method Distribution")
    plt.tight_layout()
    plt.savefig("charts/payment_pie.png", dpi=150)
    plt.show()

if __name__ == "__main__":
    df = load_data()
    import os; os.makedirs("charts", exist_ok=True)
    plot_revenue_by_category(df)
    plot_monthly_trend(df)
    plot_region_heatmap(df)
    plot_payment_distribution(df)