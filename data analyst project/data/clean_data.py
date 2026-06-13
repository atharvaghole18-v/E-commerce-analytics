import pandas as pd

def clean_data(filepath="data/sales_data.csv"):
    df = pd.read_csv(filepath)

    print("Shape before cleaning:", df.shape)
    print("Nulls:\n", df.isnull().sum())

    # Fix data types
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["year"] = df["order_date"].dt.year
    df["month"] = df["order_date"].dt.month
    df["month_name"] = df["order_date"].dt.strftime("%b")
    df["week"] = df["order_date"].dt.isocalendar().week

    # Fill nulls
    df["region"].fillna("Unknown", inplace=True)
    df["payment_method"].fillna("Other", inplace=True)

    # Remove duplicates
    df.drop_duplicates(subset=["order_id"], inplace=True)

    # Remove negative or zero revenues
    df = df[df["revenue"] > 0]

    print("Shape after cleaning:", df.shape)
    df.to_csv("data/sales_clean.csv", index=False)
    print("✅ Cleaned data saved → data/sales_clean.csv")
    return df

if __name__ == "__main__":
    clean_data()