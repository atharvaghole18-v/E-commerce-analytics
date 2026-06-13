import pandas as pd

def load_data():
    return pd.read_csv("data/sales_clean.csv", parse_dates=["order_date"])

def kpi_summary(df):
    print("=" * 40)
    print("📊 KEY PERFORMANCE INDICATORS")
    print("=" * 40)
    print(f"Total Revenue     : ₹{df['revenue'].sum():,.2f}")
    print(f"Total Orders      : {df['order_id'].nunique():,}")
    print(f"Unique Customers  : {df['customer_id'].nunique():,}")
    print(f"Avg Order Value   : ₹{df['revenue'].mean():,.2f}")
    print(f"Return Rate       : {df['returned'].mean()*100:.1f}%")

def revenue_by_category(df):
    return df.groupby("category")["revenue"].sum().sort_values(ascending=False)

def monthly_revenue_trend(df):
    return df.groupby(["year", "month"])["revenue"].sum().reset_index()

def top_customers(df, n=10):
    return (df.groupby("customer_id")["revenue"]
              .sum()
              .sort_values(ascending=False)
              .head(n))

def cohort_analysis(df):
    # First purchase month per customer
    df["order_month"] = df["order_date"].dt.to_period("M")
    cohort_df = df.groupby("customer_id")["order_month"].min().reset_index()
    cohort_df.columns = ["customer_id", "cohort_month"]
    df = df.merge(cohort_df, on="customer_id")
    df["cohort_index"] = (
        (df["order_month"] - df["cohort_month"])
        .apply(lambda x: x.n)
    )
    cohort_counts = df.groupby(["cohort_month", "cohort_index"])["customer_id"].nunique().unstack()
    cohort_size = cohort_counts.iloc[:, 0]
    retention = cohort_counts.divide(cohort_size, axis=0).round(2)
    return retention

if __name__ == "__main__":
    df = load_data()
    kpi_summary(df)
    print("\nRevenue by Category:\n", revenue_by_category(df))
    print("\nTop 10 Customers:\n", top_customers(df))